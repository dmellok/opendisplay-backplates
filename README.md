# OpenDisplay backplates for SKÅDIS and Honeycomb Storage Wall

Replacement rear shells for the Seeed Studio **OpenDisplay 7.3" Color** and **4.26" Mono** DIY kits that hang the display directly on a wall storage system. Each one is the stock rear shell with mounting features added to the outside, so the screw holes, vents, keyhole and the 4.26" battery box are unchanged and the kit's own screws are reused.

| | SKÅDIS | Honeycomb Storage Wall |
|---|---|---|
| 7.3" landscape | ![](renders/OpenDisplay_7.3_landscape_skadis.jpg) | ![](renders/OpenDisplay_7.3_landscape_honeycomb.jpg) |
| 7.3" portrait | ![](renders/OpenDisplay_7.3_portrait_skadis.jpg) | ![](renders/OpenDisplay_7.3_portrait_honeycomb.jpg) |
| 4.26" landscape | ![](renders/OpenDisplay_4.26_landscape_skadis.jpg) | ![](renders/OpenDisplay_4.26_landscape_honeycomb.jpg) |
| 4.26" portrait | ![](renders/OpenDisplay_4.26_portrait_skadis.jpg) | ![](renders/OpenDisplay_4.26_portrait_honeycomb.jpg) |

## Status

These are new designs. Fit has not been confirmed by a test print of every plate, so print one and check it before relying on it. Feedback and fixes are welcome.

## Files

- `skadis/`: four plates for IKEA SKÅDIS pegboard, as STEP and 3MF.
- `skadis/print-profiles/`: the same four plates as sliced Bambu Studio projects (X2D, 0.4 mm nozzle, 0.20 mm, PLA). They were produced with Bambu Studio's command line; open and re-slice for your own printer.
- `honeycomb/`: four plates for the Honeycomb Storage Wall (HSW), as STEP and 3MF.
- `renders/`: the pictures above.
- `source/`: the Python scripts that generate the build scripts.

## SKÅDIS version

Two angled hooks on pedestals, 80 mm apart (40 mm on the 4.26" portrait plate). The hooks are 4.5 mm wide with a 45° wedge, so they print without supports.

To fit: tilt the top of the display towards the board, feed both hooks into a pair of slots and let it drop.

## Honeycomb Storage Wall version

Two hollow hex plugs, 81.76 mm apart (40.88 mm on the 4.26" portrait plate), which push straight into two cells of the wall.

- Plug: 19.7 mm across flats, 7.5 mm deep, 1.6 mm walls.
- The top flat of each plug is a flexible tab with a 0.4 mm bump that clicks into the wider part of the cell.
- The plates assume the standard wall orientation, with a flat side of each hexagon on top (cells 40.88 mm apart along a row, rows 23.6 mm apart).

![](renders/plug_closeup.jpg)

## Printing

- Flat inner face down on the bed, hooks or plugs pointing up. No supports.
- 0.2 mm layers, 0.4 mm nozzle.
- SKÅDIS: PLA or PETG. Honeycomb: PETG is the safer choice, because the snap tab has to flex.
- Roughly 40 g for a 7.3" SKÅDIS plate and 23 g for a 4.26" one.

## Rebuilding from source

The scripts in `source/` write command scripts for [SolidCraft](https://solidcraft.app)'s `solidcraft-cli`. They start from Seeed's rear-shell STEP files, which are not included here. Download the kit 3D files from Seeed and place these two next to the scripts:

- `seeed_7.3_rear_shell_332000205.stp`
- `seeed_4.26_rear_shell_332000199.stp`

Then:

```sh
cd source
python3 gen_skadis.py        # or gen_honeycomb.py
mkdir -p out
for f in build/*.json; do
  n=$(basename "$f" .json)
  solidcraft-cli run "$f" --out "out/$n.step" --out "out/$n.3mf"
done
```

Hook and plug positions, spacing and clearances are plain numbers at the top of each script.

## Credit

Based on Seeed Studio's rear-shell CAD for the OpenDisplay DIY kits (parts 332000205 and 332000199). SKÅDIS is a trademark of Inter IKEA Systems. Honeycomb Storage Wall is a design by RostaP. This project is not affiliated with any of them.
