# InnoMaker IMX296 Mono CAD

| Directory | Contents |
| --- | --- |
| [kicad/](kicad/) | Project, schematic, board and local libraries |
| [freecad/](freecad/) | Mechanical parts, assembly documents and PCB refresh macro |
| [step/](step/) | Board, parts and complete camera exports |
| [step/components/](step/components/) | Sensor and FPC models used by KiCad |

Keep these directories together when moving the project.

Use the standalone STEP files for enclosure layout. To edit an assembly,
keep the FreeCAD documents together in [freecad/](freecad/). Both assemblies
link to **one board** and two instances of the same screw. The holders,
lens and cap live in FreeCAD. Edit the board and its electronics in KiCad.

| Configuration | FreeCAD | Standalone STEP | Model bounds in mm |
| --- | --- | --- | --- |
| M12 with 2.8 mm lens | [Assembly](freecad/IMX296_M12.FCStd) | [M12](step/IMX296_M12.step) | 39 × 39 × 33.375 |
| CS with removable cap | [Assembly](freecad/IMX296_CS.FCStd) | [CS](step/IMX296_CS.step) | 39 × 39 × 24.875 |

Both models include rear pin headers. Their tips project 8.585 mm below the
rear mounting pads. Allow extra room for plugs, the FPC and its bend.
**Measure the actual board, connectors and focused lens before machining.**
The bounds describe these particular models and exclude cables.

## Parts and coordinates

| Editable source | Geometry | STEP |
| --- | --- | --- |
| [KiCad PCB](kicad/IMX296.kicad_pcb) | Board, contacts, sensor envelope and rear components | [Board](step/pcb.step) |
| [M12 holder](freecad/M12_holder.FCStd) | InnoMaker seat | [Holder](step/M12_holder.step) |
| [M12 lens](freecad/M12_2p8mm.FCStd) | Revolved barrel, retainer, aperture and glass envelopes | [Lens](step/M12_2p8mm.step) |
| [CS holder](freecad/CS_holder.FCStd) | InnoMaker seat and base spacer | [Holder](step/CS_holder.step) |
| [CS cap](freecad/CS_cap.FCStd) | Removable cover with a solid centre | [Cap](step/CS_cap.step) |
| [Screw](freecad/Holder_screw.FCStd) | Approximate socket screw and washer | [Fastener](step/Holder_screw.step) |

The origin in each assembly is on the optical axis at the rear pad plane.
Positive Z points towards the lens. The FPC exits towards negative Y.
The KiCad grid origin is the centre of the board. The FreeCAD board link
adds 0.04 mm in Z to place the rear pads at zero. Both seats start at
Z = 1.59 mm, the front pad plane of the exported stack.

The [front photo](../docs/vendor/images/module-front.jpg) and
[manual, pages 10–11](../docs/vendor/innomaker-manual-v2.0.2.pdf#page=10)
show a green solder mask and white silkscreen. KiCad approximates the mask
with `#176846`. The manual gives no colour code. Openings in the mask expose
the pads and holes.

The KiCad reconstruction includes `IMX296-MIPI` on the front and component
outlines, connector labels and polarity marks on the back. The board and
both assembly STEP files store the mask and silkscreen as open surfaces.
Enable surface import and face colours to see them.

For M12, adjust the lens link's **Placement → Position → z** to match
the measured focus setting. Its initial 8.38 mm is an estimate based on
the 5.59 mm rear spacing in the [manual](../docs/vendor/innomaker-manual-v2.0.2.pdf)
on page 7. The drawing gives a 14 mm rim and about 16.41 mm of physical
length. The 22 mm dimension includes the rear spacing. The glass profile,
thread clearance and screw geometry are approximate. For CS, hide the
cap link to fit a lens. The CS assembly contains no lens.

## Source limits

- The [board drawing](../docs/vendor/dimensions.png) gives the 39 mm
  square outline, R2 corners, 34 mm mounting pitch and 20 mm holder pitch.
  Rotate the drawing 90° clockwise to match the [front photo](../docs/vendor/images/module-front.jpg).
  The [M12 STEP](../docs/vendor/innomaker-m12.step) has R3.5 corners.
  The PCB uses the drawing's R2, the STEP's nominal 1.6 mm thickness,
  six 2 mm bores and two 1.51 mm auxiliary holes. The drawing marks the
  latter R0.6. Check these differences on your revision.
- The [vendor models](../docs/vendor/README.md#mechanical-models) include
  open shells. The holder bodies, CS spacer and cap come from their closed
  solids, translated to the front pad plane. The M12 file identifies a
  colour variant. The Mono assembly omits the filter plates. The connector
  model uses the M12 contact row, housing and latch with overlapping volumes
  trimmed. The sensor envelope uses the central package geometry from the
  [CS STEP](../docs/vendor/innomaker-cs.step) and the pixel count and
  3.45 µm pitch in the [Sony flyer](../docs/vendor/sony-imx296llr.pdf).
  The sensor has no inferred LGA land pattern.
- The [rear photo](../docs/vendor/images/module-back.jpg) and manual
  pages 10–14 guide placement. The model assumes populated 2.54 mm headers
  at J2 and J3. The drawing indicates 2.5 mm. The stock packages marked
  `MP*` approximate occupied space. Their locations, types and counts
  are estimates. The [local footprint library](kicad/InnoMaker.pretty/) contains
  only the FPC, sensor envelope and plated mounting hole.

## Electrical scope

Open [IMX296.kicad_pro](kicad/IMX296.kicad_pro) in KiCad 10 with its standard
libraries and 3D models. The [schematic](kicad/IMX296.kicad_sch) follows manual
pages 4–5 and 10–15. J1 is the 15-contact camera interface. J2 exposes
the isolated strobe output. J3 feeds the isolated trigger input through
R4 (200 Ω), with R5 (10 kΩ) at FSIN. The drawings label the optocouplers
PS2901-1 while the text also mentions TLP281. Check the fitted devices.
The symbols use the stock LTV-356T pin arrangement for illustration.

A1 represents the unpublished circuitry. U2, U3, R4 and R5 are schematic
references only. Only the three connectors have a schematic to PCB mapping.
The project omits routing, internal power supplies and sensor wiring.
It cannot supply a production BOM or fabrication data.

## Update both assemblies

1. Save the board, then run these commands from `cad/` with KiCad 10.

   ```sh
   kicad-cli sch erc --exit-code-violations -o /tmp/imx296-erc.txt kicad/IMX296.kicad_sch
   kicad-cli pcb drc --schematic-parity --exit-code-violations -o /tmp/imx296-drc.txt kicad/IMX296.kicad_pcb
   kicad-cli pcb export step --grid-origin --include-pads \
     --include-soldermask --include-silkscreen --force \
     -o step/pcb.step kicad/IMX296.kicad_pcb
   ```

2. Open [PCB.FCStd](freecad/PCB.FCStd) in FreeCAD and activate its document.
   Run [RefreshPCB.FCMacro](freecad/RefreshPCB.FCMacro) via **Macro → Macros**.
   It imports `step/pcb.step` as one coloured shape and records
   the source SHA-256. The macro requires a flat mask and silkscreen above it
   on each side. It checks that the board and component shells are closed.
   Inspect both sides for missing models and save.
3. Reopen each assembly and recompute. Check the holes, fasteners, rear
   clearance and optical stack. Export the five top-level links together
   to the corresponding assembly STEP. Reopen each STEP and check the pad
   openings and white markings on both sides. After editing a mechanical part,
   export its `Component` group to its individual STEP and update each
   affected assembly.
4. From the package root, run `python3 -m unittest discover -s tests -p test_cad.py`.
   This checks the board digest, local models and relative links. It compares
   mask openings and silkscreen face counts on each side across all three
   STEP exports. Inspect regenerated geometry separately.

Offline checks with KiCad 10.0.9 and FreeCAD 26.3 verified schematic
parity, board re-export, link resolution after moving the files and
clearance between assembly members. These checks cover model geometry only.

[Reference scope and acceptance](https://github.com/pOmelchenko/camera_imx296/issues/9)
