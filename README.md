# Nanobowl chip layouts, revision B

Open [Nanobowl_4in.gds](cad/Nanobowl_4in.gds) at `WAFER_4IN`. Load the optional [KLayout layer colors and names](cad/Nanobowl_4in.lyp) and show all hierarchy levels. See the [wafer preview](cad/Nanobowl_4in.png) and [design guide](Nanobowl_Microfluidics.pdf).

**Use only layer 1/0 for the SU-8 mask.** For negative SU-8, the filled channels, tapers and pads are transmitting regions on an opaque field. Confirm polarity and orientation with the mask vendor. The one-wafer design assumes a common 100 µm target height. The GDS stores planar geometry in µm on a 1 nm grid.

| Experiment | GDS cell | Channels per 32 × 16 mm die | Ports per die |
| --- | --- | --- | --- |
| 1 / A, linear flow | `EXP1_LINEAR` | 200, 500, 1,000 µm from top to bottom | 6 |
| 2 / B, monolayer | `EXP2_MONOLAYER` | 1,000 µm under the well | 2 |
| 3 / C, spheroid | `EXP3_SPHEROID` | 1,000 µm under the seat | 2 |

Each channel runs along X with a 20.00 mm straight section, two 1.20 mm tapers and rounded 1.60 mm pads. Punch 1.00 mm ports at x = ±12 mm from the die center. B and C use y = 0. Their lower molds are identical. The seat sheet distinguishes C during assembly.

**Keep all three A channels on one die.** The centerlines are at y = +5, 0 and −5 mm. Each has its own inlet and outlet. Check that fittings clear the 5 mm pitch. Punch all six ports before bonding the grooved face to glass. Check isolation between neighbors. A has no membrane or well.

The nominal 100 mm wafer holds two copies of each design at x = ±17 mm and y = +18, 0 and −18 mm for A, B and C respectively. The 2 mm trim gaps leave about 7.99 mm between the outermost die corner and the circular edge. Verify edge exclusion, wafer flat, mask field, dicing and shrinkage before release.

All guide dimensions refer to path centerlines. Reference layers show wells (10/0), port punches (20/0), seat windows (30/0), seat opening (31/0), membrane (80/0), die trim (90/0), labels (91/0) and wafer (99/0). Exclude all of them from the lower mold exposure. To regenerate and check the GDS with KLayout, run `strmrun cad/build_wafer.py` from the project root.

## DXF cut files and earlier layouts

DXFs are 1:1 in **millimetres** ($INSUNITS = 4). Check the 24.00 mm port pitch on import. The original 01_A_flow.dxf, 06_combined_field_CLEAR_ONLY.dxf and 07_wafer_map_REFERENCE_ONLY.dxf show revision A with a single 100 µm channel on each A die. Use the revision B GDS above for the current wafer. The generator retains the pad and taper locations of 02_BC_flow.dxf.
* 03_BC_well_slab.dxf is for the 2 mm top PDMS slab. DIE_TRIM is the outer cut, PORT_PUNCH and WELL_PUNCH are through holes, diameters 1.0 and 6.4 mm. Check connector fit and leakage on a spare part. Use a centered 10 mm diameter track-etched membrane between the lower PDMS land and the well or seat sheet. The outer seal must close the step at both channel crossings.
* 04_C_seat_sheet.dxf is only for the added 0.25 mm PDMS layer below the well slab and above the membrane, with aligned through ports. Remove both WINDOW_CUT interiors and the SEAT_CUT circle. This leaves a 1.00 mm transverse strip with a central 0.60 mm through aperture and 0.20 mm minimum side ligaments. Cut on a carrier or mold the sheet with through openings. Transfer it to the well slab first. Check aperture and seat position under magnification. Prevent bleed under the bridge if quoting its nominal exposed area. A preformed spheroid must sit in the central opening, not in either side window. Verify retention with a size-matched bead. Cover the well and avoid abrupt exchanges.
* 05_C_overlay_REFERENCE_ONLY.dxf and 07_wafer_map_REFERENCE_ONLY.dxf show alignment. Do not fabricate these composite drawings. WAFER_REF and MEMBRANE_REF are guides. There is no compensated cutter path, process bias, wafer flat, mask frame, alignment fiducial or wafer identification on any drawing. Use port centers and sacrificial tooling for registration.

## Straight-channel calculator

Run with Python 3, no packages required. On Windows, substitute py for python if needed.

    python flow.py
    python flow.py --width 200 --height 100 --length 20 --flow 3 --mu 1.0
    python flow.py --width 1000 --height 100 --length 20 --flow 1 --mu 0.8 --line-id 500 --line-length 50

Widths, heights and tubing ID in micrometres. Lengths in mm. Q in uL/min. Viscosity in mPa s, density in kg/m3. The optional tube is a single fully filled circular line. Tube delay and channel residence are volume/flow estimates. Measure the actual step response. Neither is a predicted time of first detection. The mean stress is averaged around the wetted perimeter. The center value is at the midpoint of the wider wall. 10 dyn/cm2 = 1 Pa.

Assumptions: steady, fully developed laminar flow, incompressible Newtonian fluid, rigid no-slip walls. The rectangular Poiseuille series follows Eq. 1 at https://pmc.ncbi.nlm.nih.gov/articles/PMC4189595/ and the center shear follows its velocity gradient. Fittings, pads, taper, meniscus, deformable walls, cross-membrane flow and a cell lining are excluded. Pressure drop is axial and cannot be used directly as transmembrane pressure. Use an actual differential measurement or a calibrated head sweep.

Validation before using cells: inspect both sides of the seat, confirm the receiving well is stable, quantify transfer and device retention with the exact media and coating, then repeat for each cell configuration. Use the accompanying design guide for the study plan.
