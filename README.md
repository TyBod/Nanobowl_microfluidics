# Nanobowl chip layouts, revision A

These drawings are nominal research prototypes. Review them against the fabrication tool, tubing, stock, alignment and cell requirements before release. All DXF entities are 1:1 in **millimetres** ($INSUNITS = 4), centered at (0,0) for individual pieces. Flow runs along X. One channel per die. Check a known span (24.00 mm port pitch) on import. If the CAD reader assumes micrometres, scale millimetre coordinates by 1000. Dimensions refer to the designed master. Calibrate shrinkage and kerf on coupons.

## Mask art and cut files

* 01_A_flow.dxf and 02_BC_flow.dxf are alternative single-die SU-8 features, 0.100 mm and 1.000 mm straight widths. Each has one closed outline. The straight section is 20.00 mm between tapers. Channels flare over 1.20 mm into rounded 1.60 mm port pads centered at x = -12 and +12 mm. Trim each slab to 32 x 16 mm. For A punch 1 mm ports through the molded slab before bonding channel down on glass. No membrane or well for A.
* 06_combined_field_CLEAR_ONLY.dxf is an alternative tiled mask field for nominal 100 mm substrates. Eight closed outlines, no trim lines. A is at x = -17 mm and B/C at +17 mm. Both columns use y = -27, -9, +9, +27 mm. Verify edge exclusion, flat, mask field, tooling and dicing before use. For a smaller usable field tile fewer single dies. A thin supported film is easiest to cut before mounting each piece on its own glass.
* On a negative SU-8 process, **fill the interiors of SU8_CLEAR polygons as transmitting regions** on an opaque background to retain raised ridges. Do not expose only the outline stroke. A mask vendor must confirm polarity, units and orientation. The CAD contains no height information. Use the same field on separate 50 and 100 um masters for the recommended geometry, selecting A from 50 and B/C from 100. If using one 100 um wafer, A will be 100 x 100 um. Recalculate. No capillary coupon is included.
* 03_BC_well_slab.dxf is for the 2 mm top PDMS slab. DIE_TRIM is the outer cut, PORT_PUNCH and WELL_PUNCH are through holes, diameters 1.0 and 6.4 mm. Check connector fit and leakage on a spare part. Use a centered 10 mm diameter track-etched membrane between the lower PDMS land and the well or seat sheet. The outer seal must close the step at both channel crossings.
* 04_C_seat_sheet.dxf is only for the added 0.25 mm PDMS layer below the well slab and above the membrane, with aligned through ports. Remove both WINDOW_CUT interiors and the SEAT_CUT circle. This leaves a 1.00 mm transverse strip with a central 0.60 mm through aperture and 0.20 mm minimum side ligaments. Cut on a carrier or mold the sheet with through openings. Transfer it to the well slab first. Check aperture and seat position under magnification. Prevent bleed under the bridge if quoting its nominal exposed area. A preformed spheroid must sit in the central opening, not in either side window. Verify retention with a size-matched bead. Cover the well and avoid abrupt exchanges.
* 05_C_overlay_REFERENCE_ONLY.dxf and 07_wafer_map_REFERENCE_ONLY.dxf show alignment. Do not fabricate these composite drawings. WAFER_REF and MEMBRANE_REF are guides. There is no compensated cutter path, process bias, wafer flat, mask frame, alignment fiducial or wafer identification on any drawing. Use port centers and sacrificial tooling for registration.

## Straight-channel calculator

Run with Python 3, no packages required. On Windows, substitute py for python if needed.

    python flow.py
    python flow.py --width 100 --height 50 --length 20 --flow 3 --mu 1.0
    python flow.py --width 1000 --height 100 --length 20 --flow 1 --mu 0.8 --line-id 500 --line-length 50

Widths, heights and tubing ID in micrometres. Lengths in mm. Q in uL/min. Viscosity in mPa s, density in kg/m3. The optional tube is a single fully filled circular line. Tube delay and channel residence are volume/flow estimates. Measure the actual step response. Neither is a predicted time of first detection. The mean stress is averaged around the wetted perimeter. The center value is at the midpoint of the wider wall. 10 dyn/cm2 = 1 Pa.

Assumptions: steady, fully developed laminar flow, incompressible Newtonian fluid, rigid no-slip walls. The rectangular Poiseuille series follows Eq. 1 at https://pmc.ncbi.nlm.nih.gov/articles/PMC4189595/ and the center shear follows its velocity gradient. Fittings, pads, taper, meniscus, deformable walls, cross-membrane flow and a cell lining are excluded. Pressure drop is axial and cannot be used directly as transmembrane pressure. Use an actual differential measurement or a calibrated head sweep.

Validation before using cells: inspect both sides of the seat, confirm the receiving well is stable, quantify transfer and device retention with the exact media and coating, then repeat for each cell configuration. Use the accompanying design guide for the study plan.
