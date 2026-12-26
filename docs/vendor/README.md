# InnoMaker IMX296 Mono documentation

Start with the [InnoMaker module manual V2.0.2](innomaker-manual-v2.0.2.pdf)
dated 2026-02-04. It covers both CAM-IMX296Mono-GS and CAM-IMX296Color-GS.
The [Mono product page](https://www.inno-maker.com/product/cam-mipi296raw-trigger/)
also uses CAM-IMX296RAW. Earlier documents use CAM-MIPI296RAW.

For the configuration tested with this module, see the
[Radxa Dragon Q6A guide](../guides/sbc/radxa_dragon_q6a.md).
The vendor examples use Raspberry Pi wiring and software. Check the actual
board revision before relying on the trigger and strobe diagrams.

## Find a reference

| Topic | Manual pages | Related originals |
| --- | --- | --- |
| Sensor and module specifications | 3–4 | Sony [IMX296LLR flyer](sony-imx296llr.pdf) and [sensor family comparison](sony-imx273-287-296-297.pdf) |
| J1 camera connector and PCB dimensions | 4–6 | [Board drawing](dimensions.png), [front](images/module-front.jpg) and [back](images/module-back.jpg) |
| Lens holders and accessories | 6–10 | [Kit](images/kit.jpg), [CS dimensions](images/cs-dimensions.jpg), [adapter ring](images/cs-ring-installation.jpg) and [gallery](images/) |
| J2 strobe and J3 trigger circuits | 10–15 | [Connection example](github/1-4Images/Conection.png) and [timing diagram](github/1-4Images/Signal.jpg) |
| Raspberry Pi setup and external trigger | 16–24 | [Camera guide](github/README.md), including troubleshooting |
| Strobe and EEPROM | 24–29 | [I²C tools guide](github/i2c-tools-python-eeprom-strobe-trigger/README.md) |

### Mechanical models

| Mount | Open in CAD | Original archive | Export date | Model bounds in mm (X × Y × Z) |
| --- | --- | --- | --- | --- |
| M12 | [M12 STEP](innomaker-m12.step) | [M12 ZIP](innomaker-m12.zip) | 2025-07-23 | 39 × 39 × 14.1 |
| CS | [CS STEP](innomaker-cs.step) | [CS ZIP](innomaker-cs.zip) | 2024-05-13 | 39 × 39 × 18.8 |

Both STEP files are byte-for-byte copies of the `.stp` entries in the
vendor ZIPs. FreeCAD imported both models on 2026-12-26. Each contains
solids and open shells. The 39 × 39 mm board outline and 34 × 34 mm
mounting hole pattern agree with the [drawing](dimensions.png).

InnoMaker links both models from the Mono product page. The M12 file
identifies the design as `CAM-IMX296Color-2`. Check the actual PCB, holder
and lens clearance before using the model bounds for an enclosure.

### Product and compliance records

- [Product page](innomaker-product-2026-12-26.html) and
  [global shutter camera comparison](innomaker-comparison-2026-12-26.html).
  These HTML snapshots retain external links to scripts, styles and images.
- [CE EMC certificate](innomaker-ce.pdf) BZT252336000245EC and
  [FCC supplier's declaration](innomaker-fcc.pdf) BZT252336000246EC,
  both dated 2025-09-11.

## Earlier releases

The [archive](archive/) includes the two April 2023 releases, the May 2023
update, versions 1.2–1.6 and 2.0, and three distinct V2.0.1 PDFs.
InnoMaker reused the filename `CAM-IMX296RAW-UserManual-V2.0.pdf`.
The [2025-12-07 copy](archive/manual-v2.0.1-2025-12-07.pdf) matches the
URL cited in the Q6A guide. The file published as
[CAM-MIPIIMX296RAW-Datasheet.pdf](archive/manual-v1.5.pdf) is a module
user manual. The public sources checked here did not yield a full Sony
register datasheet or a complete module schematic.

The archive also contains the Raspberry Pi 5 strobe note in
[PDF](archive/pi5-strobe.pdf) and [Word](archive/pi5-strobe.doc),
an [earlier trigger illustration](archive/trigger-connection.png) and
the [previous I²C guide](archive/i2c-strobe-eeprom.md).
InnoMaker [removed the Jetson section](https://github.com/INNO-MAKER/cam-imx296raw-trigger/commit/01e65224ff82782ee5c3afb7a303014c97f9bf56)
on 2026-10-27. The [previous guide](github/archive-with-jetson.md) and
the [v4](archive/jetson-v4.md) and [dual v4.3](archive/jetson-dual-v4.3.md)
package notes are historical references.

## Sources and integrity

Retrieved on 2026-12-26 from InnoMaker's site, its
[camera repository](https://github.com/INNO-MAKER/cam-imx296raw-trigger/tree/c0e38c9a344406a50e6e6814e6c4309d9dae6801)
and Sony Semiconductor Solutions. [sources.json](sources.json) records
URLs, Git revisions, sizes, SHA-256 digests and unavailable pages.
See [issue #7](https://github.com/pOmelchenko/camera_imx296/issues/7)
for the archive scope and verification criteria.
The documentation host failed DNS resolution and the former wiki page
returned HTTP 404. The collection excludes driver packages, executables,
OS images and the separate USB3 Vision product line.

The 56 downloads and two extracted STEP files retain their original bytes
and notices. Identical downloads share one copy. Verify
[SHA256SUMS](SHA256SUMS) from this directory.

```sh
# macOS
shasum -a 256 -c SHA256SUMS
# Linux
sha256sum -c SHA256SUMS
```
