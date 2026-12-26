# InnoMaker IMX296 Mono

Комплект для подключения монохромной камеры глобального затвора InnoMaker CAM-IMX296Mono-GS к Radxa Dragon Q6A. В комплект входят оверлеи CAM1, CAM2 и CAM3, установщик и скрипт захвата RAW10 с превью.

На **CAM1/J14 через Radxa AC008** получен кадр 1456 × 1088 в формате `Y10P` на Ubuntu 24.04.5 с ядром `7.0.11-7-qcom`. Во время проверки на CAM2 была включена AR0234. Аппаратной проверки IMX296 на CAM2 и CAM3, съёмки при 60 кадрах/с и внешнего триггера пока нет.

## Установка на плате

Скопируйте каталог [target/sbc/radxa_dragon_q6a](target/sbc/radxa_dragon_q6a/) целиком на Q6A. В этом каталоге выполните:

```sh
sudo python3 install.py --port cam1
```

При замене камеры на занятом порту установщик запрашивает подтверждение. Опция `--replace` позволяет подтвердить замену заранее. После применения конфигурации и обычной перезагрузки выполните `python3 capture.py --port cam1`.

[Подключение, установка и диагностика на Radxa Dragon Q6A](docs/guides/sbc/radxa_dragon_q6a.md)

[InnoMaker & Sony · PDF, STEP, SHA-256](docs/vendor/README.md)

## CAD

The [KiCad project](cad/kicad/IMX296.kicad_pro) supplies one populated board to
both FreeCAD assemblies. The [schematic](cad/kicad/IMX296.kicad_sch) covers the
camera connector and the published trigger and strobe circuits.
The [board STEP](cad/step/pcb.step) and both assembly exports show the green
solder mask and white silkscreen on both sides. Enable surfaces and face
colours in your STEP viewer to see both layers.

| Configuration | FreeCAD | Standalone STEP |
| --- | --- | --- |
| M12 with 2.8 mm lens | [Assembly](cad/freecad/IMX296_M12.FCStd) | [M12](cad/step/IMX296_M12.step) |
| CS with removable cap | [Assembly](cad/freecad/IMX296_CS.FCStd) | [CS](cad/step/IMX296_CS.step) |

These are unofficial layout models. See the [CAD notes](cad/README.md)
for source drawings, estimates, clearances and instructions to update both
assemblies after editing the [PCB](cad/kicad/IMX296.kicad_pcb).

## Qualification issues

- Alternate ports · [#4](https://github.com/pOmelchenko/camera_imx296/issues/4)
- External trigger · [#5](https://github.com/pOmelchenko/camera_imx296/issues/5)

Check the linked issues for scope, prerequisites and current decisions.
Only the documented test configuration carries a hardware result.
