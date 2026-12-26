"""Check the IMX296 KiCad to FreeCAD handoff without CAD dependencies."""
from hashlib import sha256
from pathlib import Path
import re
import unittest
from xml.etree import ElementTree
from zipfile import ZipFile


CAD = Path(__file__).resolve().parents[1] / "cad"
KICAD = CAD / "kicad"
FREECAD = CAD / "freecad"
STEP = CAD / "step"


def document(filename):
    with ZipFile(FREECAD / filename) as archive:
        return ElementTree.fromstring(archive.read("Document.xml"))


class CameraAssemblyTests(unittest.TestCase):
    def test_mask_and_silkscreen_survive_assembly_export(self):
        def layer_profile(step):
            # Follow each open face to its plane origin in the exported PCB.
            faces = re.findall(rb"OPEN_SHELL\('[^']*',\s*\((#\d+)\)\)", step)
            planes = dict(re.findall(rb"(#\d+)\s*=\s*PLANE\('[^']*',\s*(#\d+)\)", step))
            origins = dict(re.findall(
                rb"(#\d+)\s*=\s*AXIS2_PLACEMENT_3D\('[^']*',\s*(#\d+),", step
            ))
            heights = dict(re.findall(
                rb"(#\d+)\s*=\s*CARTESIAN_POINT\('[^']*',\s*\([^,)]+,[^,)]+,([^)]+)\)\)", step
            ))
            layers = {}
            open_faces = set(faces)
            for face, bounds, plane in re.findall(
                rb"(#\d+)\s*=\s*ADVANCED_FACE\('[^']*',\s*\(([^)]+)\),\s*(#\d+),", step
            ):
                if face in open_faces:
                    z = float(heights[origins[planes[plane]]])
                    layers.setdefault(z, []).append(bounds.count(b"#") - 1)

            # From back to front, the two masks sit between the two ink layers.
            # Each mask has one face with openings for the pads and holes.
            self.assertEqual(sum(map(len, layers.values())), len(faces))
            self.assertEqual(len(layers), 4, "Expected mask and silkscreen on each side")
            profile = [sorted(layers[z]) for z in sorted(layers)]
            for mask in profile[1:3]:
                self.assertEqual(len(mask), 1)
                self.assertGreater(mask[0], 0)
            return profile

        board = (STEP / "pcb.step").read_bytes()
        self.assertEqual(board.count(b"PRODUCT('IMX296_soldermask'"), 2)
        self.assertEqual(board.count(b"PRODUCT('IMX296_silkscreen'"), 2)
        expected = layer_profile(board)
        for mount in ("M12", "CS"):
            with self.subTest(mount=mount):
                assembly = (STEP / f"IMX296_{mount}.step").read_bytes()
                self.assertEqual(layer_profile(assembly), expected)

    def test_pcb_snapshot_matches_kicad_export(self):
        digest = document("PCB.FCStd").find(
            "./ObjectData/Object[@name='PCB']/Properties/Property[@name='SourceSHA256']/String"
        )
        self.assertIsNotNone(digest)
        self.assertEqual(
            digest.get("value"),
            sha256((STEP / "pcb.step").read_bytes()).hexdigest(),
            "Run cad/freecad/RefreshPCB.FCMacro in PCB.FCStd and save after re-exporting pcb.step",
        )

    def test_relative_links_reuse_the_board_and_screws(self):
        for mount, accessory in (("M12", "M12_2p8mm"), ("CS", "CS_cap")):
            with self.subTest(mount=mount):
                assembly = "IMX296_" + mount
                doc = document(assembly + ".FCStd")
                links = doc.findall(".//Property[@name='LinkedObject']/XLink")
                self.assertCountEqual(
                    [link.get("file") for link in links],
                    ["PCB.FCStd", mount + "_holder.FCStd", accessory + ".FCStd",
                     "Holder_screw.FCStd", "Holder_screw.FCStd"],
                )
                for link in links:
                    source = link.get("file")
                    objects = document(source).findall("./Objects/Object")
                    self.assertIn(link.get("name"), {obj.get("name") for obj in objects})
                    export = "pcb.step" if source == "PCB.FCStd" else Path(source).with_suffix(".step")
                    self.assertTrue((STEP / export).is_file(), export)
                self.assertTrue((STEP / (assembly + ".step")).is_file())

    def test_board_uses_only_electronic_models(self):
        board = (KICAD / "IMX296.kicad_pcb").read_text(encoding="utf-8")
        models = set(re.findall(r'\(model\s+"([^"]+)"', board))
        local = {path for path in models if not path.startswith("${KICAD10_3DMODEL_DIR}/")}
        self.assertEqual(local, {
            "${KIPRJMOD}/../step/components/FPC_15P_P1.0.step",
            "${KIPRJMOD}/../step/components/IMX296LLR_envelope.step",
        })
        for path in local:
            self.assertTrue((KICAD / path.removeprefix("${KIPRJMOD}/")).is_file())
            footprint = KICAD / "InnoMaker.pretty" / (Path(path).stem + ".kicad_mod")
            self.assertIn(path, footprint.read_text(encoding="utf-8"))
