# BeeGentle Bee Vacuum (Design A)

**Turn a $20 handheld bug vacuum into a gentle bumble bee catcher with five small 3D-printed parts.**

The bee goes in through a wide funnel and lands in a clear 50 mL tube. A stainless mesh disc at the back of the tube stops it from reaching the vacuum. Pull the tube out, cap both ends, and the bee is in a clear vial you can see through. Swap in a fresh tube and you're ready for the next one.

Designed by **FIRST LEGO League Challenge team #75593, Indigo Mutant Coding Snails**, for our 2026 BIOGLOW season Innovation Project, the *BeeGentle Kit*.

<p align="center"><img src="images/05_assembled.jpg" alt="The assembled bee vacuum with a tube set and a funnel cap" width="720"></p>

**Quick links:** [Parts to buy](#1-buy-the-parts) · [Print files](#2-print-the-parts) · [Build a tube set](#3-build-a-tube-set) · [Assemble](#4-assemble-the-vacuum) · [Fit tips](#fit-tips) · [Download everything (zip)](https://github.com/Indigo-Mutant-Coding-Snails/bee-vacuum/archive/refs/heads/main.zip)

---

## How it fits together

<p align="center"><img src="images/exploded_view.png" alt="Exploded view: vacuum nozzle, A1 rear piece, then the tube set (A2 mesh cap, mesh disc, 50 mL tube, A3 funnel), with the C1 and C2 caps" width="900"></p>

| Part | What it does |
|---|---|
| **A1** rear piece | Pushes onto the vacuum nozzle and stays there. Holds a tube set. |
| **A2** mesh cap | Holds the mesh disc. Glued to the back of the tube. |
| **A3** funnel | Wide funnel that screws onto the tube's own thread. |
| **C1** funnel cap | Push-on cap that closes the funnel after a catch. |
| **C2** mesh end cap | Push-on cap that closes the mesh end after a catch. |

A **tube set** is one tube with A2 (and the mesh) glued on the back and A3 screwed on the front. Make one tube set for each bee you want to hold at the same time; we use two.

---

## 1. Buy the parts

| Item | What we used | How many | Notes |
|---|---|---|---|
| Handheld bug vacuum | **ZLieatmp Bug Vacuum Catcher with Long Nozzle** (cordless, about $20). [Amazon](https://a.co/d/0j1B5tcN) | 1 | A1 is sized for this vacuum's nozzle. Using another vacuum? See [Different vacuum](#using-a-different-vacuum). |
| 50 mL centrifuge tubes | **SimPure Centrifuge Tubes 50 mL**, polypropylene, screw caps, 25-pack. [Amazon](https://a.co/d/08zc07I3) | 1 per tube set | Our funnel thread is tuned to these tubes. |
| Mesh discs | **GLRXMX 25.4 mm (1 in) stainless steel 60-mesh filter discs**, 60-pack. [Amazon](https://a.co/d/0gAqE3O8) | 1 per tube set | |
| Glue | **Loctite Plastics Bonding System** (activator pen + super glue) | 1 | The tubes are polypropylene, which ordinary glue won't hold. |
| PLA filament | Any PLA | about 90 g | About 25 g for A1 and 32 g per tube set (A2, A3, C1, C2). |
| Sandpaper | 220 and 400 grit | | |
| Electrical tape | | | Only if a fit is loose. |

**Tools:** a 3D printer (we used a Bambu Lab A1 mini), a fine-tooth saw or tube cutter, a ruler and a marker.

---

## 2. Print the parts

| | File | What it is | How many | Print it |
|---|---|---|---|---|
| <img src="images/parts/T1_thread_test_ring.png" width="90" alt="T1"> | [`T1_thread_test_ring.stl`](stl/T1_thread_test_ring.stl) | Thread check. **Print this first.** | 1 | Flat side down |
| <img src="images/parts/A1_rear_piece.png" width="90" alt="A1"> | [`A1_rear_piece.stl`](stl/A1_rear_piece.stl) | Rear piece, fits the vacuum | 1 | Socket end (wide end) down |
| <img src="images/parts/A2_screen_cap.png" width="90" alt="A2"> | [`A2_screen_cap.stl`](stl/A2_screen_cap.stl) | Mesh cap | 1 per tube set | Spokes down |
| <img src="images/parts/A3_front_piece.png" width="90" alt="A3"> | [`A3_front_piece.stl`](stl/A3_front_piece.stl) | Funnel | 1 per tube set | Funnel mouth (wide end) down, with a brim |
| <img src="images/parts/C1_funnel_cap.png" width="90" alt="C1"> | [`C1_funnel_cap.stl`](stl/C1_funnel_cap.stl) | Funnel cap | 1 per tube set | Open side up |
| <img src="images/parts/C2_screen_end_cap.png" width="90" alt="C2"> | [`C2_screen_end_cap.stl`](stl/C2_screen_end_cap.stl) | Mesh end cap | 1 per tube set | Open side up |

The STL files are already turned the right way up for printing.

### Print settings (Bambu Studio, PLA)

We tuned every fit with these settings on a Bambu Lab A1 mini. Other printers should be close; print `T1` first to check.

- **Layer height:** 0.12 mm for A3 and T1 (they have a thread), 0.2 mm for everything else.
- **Walls:** 4. **Top/bottom shell layers:** 5. **Infill:** 15%.
- **X-Y hole and X-Y contour compensation:** 0. **Auto circle holes-contour compensation:** off.
- **Elephant foot compensation:** 0.15.
- **Supports:** off.
- **Brim:** A3 only, outer brim, 5 mm (it stands on a thin ring). No brim on the other parts.
- **Nozzle:** 220 °C first layer, 215 °C after that.

**Check the thread:** screw `T1` onto a tube's threaded end. It should go on straight and close in **less than one turn** (the tube has a two-start thread). If it's very tight or loose, see [Change the design](#change-the-design).

---

## 3. Build a tube set

Do this once for each tube set.

1. **Cut the tube.** Measure **100 mm from the threaded end** and cut straight across. Keep the threaded end. Sand the cut end flat.
2. **Dry-fit.** Drop a mesh disc onto A2's inner ledge and push the tube's cut end into A2 until it stops. Mark the tube at A2's edge, then take it apart.
3. **Glue A2 to the tube** with the Loctite Plastics Bonding System:
    1. Lightly sand the outside of the tube's last 10 mm (up to your mark) with 220 grit and wipe it clean.
    2. Paint the **activator** on that band of the tube and on A2's inside ribs. Wait **60 seconds**.
    3. Put the mesh disc back on A2's ledge.
    4. Put 3–4 small dots of glue on the tube band, 3–5 mm back from the cut end, so no glue reaches the mesh.
    5. Push the tube into A2 up to your mark and hold for **30 seconds**.
    6. Let it cure for **24 hours** in a well-ventilated spot.
4. **Add the funnel.** Screw A3 onto the tube's threaded end.

<p align="center">
  <img src="images/08_mesh_end.jpg" alt="The mesh end of a tube set: the stainless mesh disc held by A2" width="340">
  <img src="images/06_caps_off.jpg" alt="A finished tube set with its C2 and C1 caps beside it" width="340">
</p>
<p align="center"><em>Left: the mesh end (A2). Right: a finished tube set with its two caps.</em></p>

---

## 4. Assemble the vacuum

1. **Fit A1.** Push A1 onto the vacuum nozzle until it sits flat against the dust cup. It stays there from now on.
2. **Insert a tube set.** Take both caps off. Slide the tube set into A1, mesh end first, until it stops.
3. **Check the suction.** Switch on and feel for a pull at the funnel. Switch off.

<p align="center">
  <img src="images/02_A1_next_to_nozzle.jpg" alt="A1 next to the vacuum nozzle" width="340">
  <img src="images/03_A1_on_nozzle.jpg" alt="A1 pushed onto the vacuum nozzle" width="340">
</p>
<p align="center"><em>Step 1: A1 next to the nozzle, then pushed on.</em></p>

<p align="center">
  <img src="images/04_tube_set_and_A1.jpg" alt="A tube set ready to slide into A1, mesh end first" width="340">
  <img src="images/05_assembled.jpg" alt="The assembled vacuum" width="340">
</p>
<p align="center"><em>Step 2: slide the tube set in, mesh end first.</em></p>

---

## 5. Catch a bee

1. Switch on and bring the funnel slowly over the bee.
2. Once the bee is in the tube, **switch off**.
3. Pull the tube set straight out of A1. Twist gently if it's snug.
4. Push **C2** onto the mesh end and **C1** onto the funnel.
5. Slide in another tube set for the next bee.

<p align="center"><img src="images/07_capped.jpg" alt="A tube set with C2 on the mesh end and C1 on the funnel" width="300"></p>

To release the bee, take off C1 and let it walk out through the funnel.

---

## Fit tips

Printers and filaments vary, so a fit may come out a little tight or loose.

- **Too tight?** Lightly sand the outside of the part that slides in, using fine sandpaper (220–400 grit). Twist it inside folded sandpaper and test often. For example, sand the mesh end of the tube set if it's tight in A1 or under a C2 cap, and the funnel rim if a C1 cap is tight.
- **Too loose?** Wrap a single layer of electrical tape around the part that slides in.

## Care

- PLA softens above about 55 °C (130 °F): keep the parts out of hot cars and direct sun.
- Rinse by hand in lukewarm water and let air-dry. Weak suction? Rinse the mesh and clean the vacuum's filter.

---

## Change the design

Everything is in [`fusion/`](fusion/):

- [`Bee_Vacuum_Design_A.f3d`](fusion/Bee_Vacuum_Design_A.f3d): the Autodesk Fusion model. Open it and use **Modify › Change Parameters**.
- [`fusion_build_design_a.py`](fusion/fusion_build_design_a.py): a script that builds the whole model from scratch. In Fusion, run it from **Utilities › Scripts and Add-Ins**. Every size is listed at the top of the script.

### Our final sizes

| Part | What | Size |
|---|---|---|
| Thread (A3, T1) | Starts, spacing | Two-start, 3.05 mm spacing (6.1 mm per turn), 0.40 mm room per side |
| A1 spigot | Diameter (base → tip), length | 27.5 → 27.2 mm, 41 mm |
| A1 skirt | Inside diameter, depth | 32.4 mm, 22.4 mm |
| A1 socket | Inside diameter | 32.2 mm |
| A2 | Outside diameter / grip ribs on the tube | 32.15 mm / 6 ribs, 2 mm wide × 0.45 mm |
| A3 rim | Outside diameter, height | 44.4 mm, 10 mm |
| C1, C2 | Bore / grip ribs | 0.6 mm wider than the part they cover / 6 ribs, 2 mm wide × 0.35 mm |

**Rule of thumb from our fit tests:** for a push-on fit, make the bore 0.6 mm bigger than the part it covers and add six 2 mm-wide crush ribs. Ribs of 0.35 mm gripped well on PLA parts, and 0.45 mm on the polypropylene tube.

### Using a different vacuum

A1 is the only part that depends on the vacuum. Our vacuum's nozzle:

| Measurement | Size |
|---|---|
| Nozzle outside / inside diameter | 31.6 mm / 27.2 mm |
| Nozzle tip | Cut at an angle (about 70°) |
| Flat face of the dust cup around the nozzle | 47.3 mm across |
| Nozzle depth (rim to inner end) | about 36 mm |

If yours is different, change A1's spigot and skirt sizes in the Fusion model, and print a short test piece before the full part.

---

## Files

```
stl/       print files: A1, A2, A3, C1, C2, T1
fusion/    Fusion model (.f3d) and build script (.py)
images/    photos and renders used on this page
```

## Questions and ideas

Built one, or have an idea to make it better? Open an [issue](https://github.com/Indigo-Mutant-Coding-Snails/bee-vacuum/issues). We'd love to hear how it works for you.

## License

- Designs, STL files, photos and instructions: [Creative Commons Attribution 4.0 (CC BY 4.0)](https://creativecommons.org/licenses/by/4.0/)
- `fusion_build_design_a.py`: [MIT License](LICENSE-CODE)

You're welcome to build, change and share it. Please credit **FLL team #75593, Indigo Mutant Coding Snails**.

<sub>Design A, version 1.0 (December 2026).</sub>
