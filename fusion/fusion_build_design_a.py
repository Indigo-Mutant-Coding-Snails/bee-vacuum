"""
Bee Vacuum - Design A (straight-through tube) - Fusion builder script
Team 75593 Indigo Mutant Coding Snails - BeeGentle Kit

Run in Fusion (Utilities > Add-Ins > Scripts and Add-Ins > + > pick this file > Run).
It opens a NEW design, adds every key size as a User Parameter (Modify > Change Parameters),
and builds five components as normal timeline features:
  A1 rear piece, A2 screen cap, A3 front piece, T1 thread test ring, T2 spigot + skirt gauge
A1 has a skirt that slides over the vacuum's slanted nozzle and stops square on the
flat dust-cup face (the nozzle tip is cut at ~70 deg, so a flat collar can't seat on it).
All parts are already oriented for printing (Z up = print direction).

Live parameters: diameters, lengths, taper angles, wall sizes. Change them in
Change Parameters and the model updates.
The thread follows the shoulder when funnel/intake sizes change.
Built from values at run time (NOT live): the thread's own sizes (pitch, diameters),
the A1 snap ridge, the A2 spokes and grip ribs. If you change any Thread*, Cap*Rib*,
Snap* or Spoke* value, edit PARAMS below and run the script again.
"""
import adsk.core, adsk.fusion, math

# name, expression, unit, comment
PARAMS = [
    # measured
    ("NozzleOD",        "31.6 mm", "mm", "vacuum nozzle outside diameter"),
    ("NozzleLong",      "21.4 mm", "mm", "slanted nozzle: long edge sticks out this far past the flat dust-cup face"),
    ("NozzleShort",     "10.4 mm", "mm", "slanted nozzle: short edge past the flat face (info only)"),
    ("NozzleSleeve",    "35.7 mm", "mm", "long edge of nozzle to its inner end inside the dust cup"),
    ("FilterFromLong",  "57.2 mm", "mm", "long edge of nozzle to top of filter (info only)"),
    ("FlatFaceD",       "47.3 mm", "mm", "flat face around the nozzle (skirt must fit inside this)"),
    ("ThreadPeaksD",    "31.4 mm", "mm", "50 mL tube thread, across the peaks"),
    ("CapRidgesD",      "29.3 mm", "mm", "tube's own cap, inside across ridges"),
    ("ThreadPitch",     "3.05 mm", "mm", "peak-to-peak spacing on the tube (NOT live; round 3: 2.9/3.05/3.2 all fit, 3.05 chosen)"),
    ("ThreadStarts",    "2", "", "tube thread is TWO-START (cap closes in <1 turn); lead = starts x pitch (NOT live)"),
    # fit clearances
    ("SpigotOD_Base",   "27.5 mm", "mm", "spigot OD at roof - grip (round-2 T2-2 winner; 27.3 loose, 27.7 too tight)"),
    ("SpigotOD_Tip",    "27.2 mm", "mm", "spigot OD at tip (slightly smaller so the deep end can't bind)"),
    ("ThreadRadialGap", "0.40 mm", "mm", "room on our ridges, per side (round 3 at 0.45 fit but a bit looser than the original cap)"),
    ("ThreadRootGap",   "0.40 mm", "mm", "room for the tube's thread peaks, per side (round 1 was 0.30)"),
    ("ThreadCrestFlat", "0.3 mm", "mm", "flat tip of our thread ridge (NOT live)"),
    ("ThreadUpperFlank","0.25 mm", "mm", "axial run of the steep upward-facing flank (NOT live)"),
    ("CapSleeveID",     "28.6 mm", "mm", "screen cap bore before grip ribs"),
    ("CapRibHeight",    "0.45 mm", "mm", "grip rib height (NOT live). Round 4: 0.35 a bit loose, 0.45 good, 0.55 too tight"),
    ("CapRibWidth",     "2 mm",   "mm", "grip rib width (NOT live)"),
    ("CapRibCount",     "6",      "",   "number of grip ribs (NOT live)"),
    ("SocketGap",       "0.05 mm", "mm", "rear socket ID minus A2 OD. Round 5: A2 OD 32.15 chosen (32.0 loose)"),
    # design choices
    ("SpigotPastFace",  "18.6 mm", "mm", "spigot tip depth past the flat face (filter is 35.8 past it)"),
    ("SkirtGap",        "0.4 mm", "mm", "room between skirt and nozzle outside, per side"),
    ("SkirtClear",      "1.0 mm", "mm", "gap between nozzle long edge and A1 roof, so the skirt seats first"),
    ("SpigotWall",      "1.65 mm", "mm", "spigot wall at tip"),
    ("SnapRidge",       "0 mm",   "mm", "click ridge past sleeve end; 0 = none (removed: T2-2 grip is enough) (NOT live)"),
    ("CollarOD",        "38 mm",  "mm", "A1 outside diameter (body and skirt); must be < FlatFaceD"),
    ("CollarHeight",    "19 mm",  "mm", "A1 body below the roof (socket side)"),
    ("SocketDepth",     "12 mm",  "mm", "A1 socket depth for screen cap"),
    ("GaugeCollar",     "3 mm",   "mm", "T2 collar height"),
    ("GaugeSpigot",     "26 mm",  "mm", "T2 spigot length (tip ends just past the flat face)"),
    ("BoreD",           "24 mm",  "mm", "front intake bore"),
    ("FunnelMouthD",    "40 mm",  "mm", "funnel opening"),
    ("FunnelHalfAngle", "30 deg", "deg", "funnel angle from axis (<=35 no supports)"),
    ("IntakeLength",    "20 mm",  "mm", "straight bore between funnel and tube"),
    ("Wall",            "2.2 mm", "mm", "general wall"),
    ("CupRibGap",       "0.6 mm", "mm", "cap bore minus the OD it fits over (C1: A3 rim, C2: A2)"),
    ("CupRibHeight",    "0.35 mm", "mm", "cap grip ribs (NOT live). Round 6: C1-R2 0.35 chosen (0.1 mm squeeze)"),
    ("RimHeight",       "10 mm",  "mm", "straight rim at A3's funnel mouth for the funnel cap (cap depth matches)"),
    ("CupWall",         "1.6 mm", "mm", "cap wall"),
    ("CupFloor",        "1.6 mm", "mm", "cap closed end thickness"),
    ("EndCapDepth",     "8 mm",   "mm", "screen-end cap depth over A2"),
    ("FrontThreadLen",  "10 mm",  "mm", "female thread length in A3/T1"),
    ("ThreadWall",      "2.4 mm", "mm", "wall outside the thread groove"),
    ("T1Floor",         "2 mm",   "mm", "T1 flange below the thread"),
    ("CapDepth",        "10 mm",  "mm", "how far the tube goes into the screen cap"),
    ("CapWall",         "1.775 mm", "mm", "A2 wall: OD 28.6 + 2 x 1.775 = 32.15; with SocketGap 0.05 the A1 socket stays 32.2"),
    ("LedgeWidth",      "2.1 mm", "mm", "ledge the screen rests on"),
    ("LedgeThick",      "1.2 mm", "mm", "ledge thickness"),
    ("SpokeWidth",      "1.2 mm", "mm", "spoke width (NOT live)"),
    # derived (edit the inputs above, not these)
    ("SkirtID",         "NozzleOD + 2 * SkirtGap", "mm", "derived"),
    ("SkirtDepth",      "NozzleLong + SkirtClear", "mm", "derived: skirt end sits on the flat face"),
    ("SpigotLength",    "SkirtDepth + SpigotPastFace", "mm", "derived: roof to spigot tip"),
    ("SpigotBore",      "SpigotOD_Tip - 2 * SpigotWall", "mm", "derived"),
    ("SpigotTaper",     "atan((SpigotOD_Base - SpigotOD_Tip) / 2 / SpigotLength)", "deg", "derived"),
    ("CapOD",           "CapSleeveID + 2 * CapWall", "mm", "derived"),
    ("CapHeight",       "LedgeThick + CapDepth", "mm", "derived"),
    ("SocketID",        "CapOD + SocketGap", "mm", "derived"),
    ("ThreadCrestD",    "CapRidgesD + 2 * ThreadRadialGap", "mm", "derived: our ridge tips"),
    ("ThreadRootD",     "ThreadPeaksD + 2 * ThreadRootGap", "mm", "derived: our groove"),
    ("ThreadOD",        "ThreadRootD + 2 * ThreadWall", "mm", "derived"),
    ("FunnelLen",       "(FunnelMouthD - BoreD) / 2 / tan(FunnelHalfAngle)", "mm", "derived"),
    ("RimOD",           "FunnelMouthD + 2 * Wall", "mm", "derived: A3 rim outside diameter"),
    ("A3ShoulderZ",     "FunnelLen + IntakeLength + (ThreadOD - BoreD) / 2 - Wall", "mm", "derived"),
]

V = adsk.core.ValueInput.createByString
P3 = adsk.core.Point3D.create
NEW = adsk.fusion.FeatureOperations.NewBodyFeatureOperation
JOIN = adsk.fusion.FeatureOperations.JoinFeatureOperation
CUT = adsk.fusion.FeatureOperations.CutFeatureOperation
POS = adsk.fusion.ExtentDirections.PositiveExtentDirection
NEG = adsk.fusion.ExtentDirections.NegativeExtentDirection

des = None


def mm(name):
    """current value of a parameter in mm (or deg for angles)"""
    p = des.userParameters.itemByName(name)
    if p.unit == "":
        return p.value
    return p.value * (180 / math.pi if p.unit == "deg" else 10.0)


def plane(comp, z_expr):
    if z_expr is None:
        return comp.xYConstructionPlane
    pi = comp.constructionPlanes.createInput()
    pi.setByOffset(comp.xYConstructionPlane, V(z_expr))
    pl = comp.constructionPlanes.add(pi)
    pl.isLightBulbOn = False
    return pl


def circle(comp, pl, d_expr):
    sk = comp.sketches.add(pl)
    c = sk.sketchCurves.sketchCircles.addByCenterRadius(P3(0, 0, 0), 1.0)
    sk.geometricConstraints.addCoincident(c.centerSketchPoint, sk.originPoint)
    d = sk.sketchDimensions.addDiameterDimension(c, P3(1.2, 1.2, 0))
    d.parameter.expression = d_expr
    return sk.profiles.item(0)


def extrude(comp, prof, dist, op, taper="0 deg", neg=False, bodies=None):
    ex = comp.features.extrudeFeatures
    inp = ex.createInput(prof, op)
    inp.setOneSideExtent(adsk.fusion.DistanceExtentDefinition.create(V(dist)),
                         NEG if neg else POS, V(taper))
    if bodies is not None:
        inp.participantBodies = bodies
    return ex.add(inp)


def disc(comp, z_expr, d_expr, dist, op, taper="0 deg", neg=False, body=None):
    return extrude(comp, circle(comp, plane(comp, z_expr), d_expr), dist, op, taper, neg,
                   [body] if body else None)


def polygon_sketch(comp, pl, pts_mm, model_xz=False):
    """closed polyline. pts in mm. model_xz: points are (x, z) in the component XZ plane"""
    sk = comp.sketches.add(pl)
    lines = sk.sketchCurves.sketchLines
    if model_xz:
        P = [sk.modelToSketchSpace(P3(x / 10, 0, z / 10)) for x, z in pts_mm]
    else:
        P = [P3(x / 10, y / 10, 0) for x, y in pts_mm]
    for i in range(len(P)):
        lines.addByTwoPoints(P[i], P[(i + 1) % len(P)])
    return sk


def circ_edges(body, z, r, tol=0.05):
    oc = adsk.core.ObjectCollection.create()
    for e in body.edges:
        g = e.geometry
        if g.curveType == adsk.core.Curve3DTypes.Circle3DCurveType:
            if abs(g.center.z * 10 - z) < tol and abs(g.radius * 10 - r) < tol:
                oc.add(e)
    return oc


def chamfer(comp, body, z, r, size):
    edges = circ_edges(body, z, r)
    if edges.count == 0:
        raise RuntimeError("chamfer edge not found z=%.2f r=%.2f" % (z, r))
    ch = comp.features.chamferFeatures
    inp = ch.createInput2()
    inp.chamferEdgeSets.addEqualDistanceChamferEdgeSet(edges, V(size), False)
    return ch.add(inp)


def new_comp(name, x_mm):
    m = adsk.core.Matrix3D.create()
    m.translation = adsk.core.Vector3D.create(x_mm / 10, 0, 0)
    occ = des.rootComponent.occurrences.addNewComponent(m)
    occ.component.name = name
    return occ.component


# ------------------------------------------------------------------ thread
def thread(comp, body, zt0_expr, rr=None, rc=None, pitch=None, starts=None):
    """RH internal thread ridge(s), swept along helices, joined to body.
    The 50 mL tube has a TWO-START thread (found in round-2 tests): ThreadStarts ridges, evenly
    spaced around the circle; neighbouring peaks are ThreadPitch apart, so each ridge advances
    lead = ThreadStarts x ThreadPitch per turn.
    Profile (thin ridge, wide groove): the downward-facing flank is 45 deg so it prints without
    supports; the upward-facing flank is steep (ThreadUpperFlank); flat crest ThreadCrestFlat.
    The helix sketches sit on a plane at zt0_expr and each profile on a plane at its helix start,
    so the thread moves with the shoulder when funnel/intake parameters change.
    rr, rc (mm), pitch (mm), starts override the parameters (used for fit-test variants)."""
    P = pitch if pitch is not None else mm("ThreadPitch")
    N = int(round(starts if starts is not None else mm("ThreadStarts")))
    L = N * P                              # lead: advance per turn of one ridge
    rr = rr if rr is not None else mm("ThreadRootD") / 2
    rc = rc if rc is not None else mm("ThreadCrestD") / 2
    h = rr - rc                            # ridge height
    lo, cr, upf = h, mm("ThreadCrestFlat"), mm("ThreadUpperFlank")
    base = lo + cr + upf                   # ridge width at the root
    hw = base / 2
    zs = -0.4                              # start a little inside the shoulder/floor (relative)
    ze = mm("FrontThreadLen") + hw + 0.4   # run past the top, trimmed afterwards
    rm = (rr + rc) / 2
    turns = (ze - zs) / L
    pl = plane(comp, zt0_expr)
    zs_abs = mm(zt0_expr) + zs             # zt0_expr is a parameter name
    feats = []
    for j in range(N):
        ph = 2 * math.pi * j / N           # start angle of this ridge
        pts = adsk.core.ObjectCollection.create()
        n = int(math.ceil(turns * 36))
        for k in range(n + 1):
            t = 2 * math.pi * turns * k / n
            pts.add(P3(rm * math.cos(t + ph) / 10, rm * math.sin(t + ph) / 10,
                       (zs + L * t / (2 * math.pi)) / 10))
        hsk = comp.sketches.add(pl)
        hsk.name = "Thread helix %d" % (j + 1)
        spline = hsk.sketchCurves.sketchFittedSplines.add(pts)
        path = comp.features.createPath(spline, False)
        # profile plane: perpendicular to the helix at its start (moves with the helix)
        cpi = comp.constructionPlanes.createInput()
        cpi.setByDistanceOnPath(path, V("0"))
        ppl = comp.constructionPlanes.add(cpi)
        ppl.isLightBulbOn = False
        prof_sk = comp.sketches.add(ppl)
        prof_sk.name = "Thread profile %d" % (j + 1)
        z0 = zs_abs - hw
        Q = [(rr + 0.3, z0), (rr, z0), (rc, z0 + lo),
             (rc, z0 + lo + cr), (rr, z0 + base), (rr + 0.3, z0 + base)]
        cs, sn = math.cos(ph), math.sin(ph)
        S = [prof_sk.modelToSketchSpace(P3(x * cs / 10, x * sn / 10, z / 10)) for x, z in Q]
        for s_ in S:
            s_.z = 0
        for i in range(len(S)):
            prof_sk.sketchCurves.sketchLines.addByTwoPoints(S[i], S[(i + 1) % len(S)])
        sw = comp.features.sweepFeatures
        inp = sw.createInput(prof_sk.profiles.item(0), path, JOIN)
        inp.orientation = adsk.fusion.SweepOrientationTypes.PerpendicularOrientationType
        inp.participantBodies = [body]
        f = sw.add(inp)
        f.name = "Thread ridge %d" % (j + 1)
        feats.append(f)
    return feats


def trim_top_and_leadin(comp, body, z_top_expr):
    # remove anything of the ridge above the top face
    disc(comp, z_top_expr, "ThreadOD + 20 mm", "10 mm", CUT, body=body).name = "Trim thread top"
    # lead-in chamfer: cone from ThreadRootD+1 at the top to ThreadRootD 1 mm down
    disc(comp, z_top_expr, "ThreadRootD + 1 mm", "1 mm", CUT, taper="-atan(0.5)", neg=True,
         body=body).name = "Thread lead-in"


# ------------------------------------------------------------------ parts
def skirt(comp, body, roof_expr):
    """Tube that slides over the slanted nozzle and lands square on the flat dust-cup face."""
    disc(comp, roof_expr, "CollarOD", "SkirtDepth", JOIN, body=body).name = "Skirt"
    disc(comp, roof_expr, "SkirtID", "SkirtDepth", CUT, body=body).name = "Skirt bore"


def skirt_chamfers(comp, body, roof):
    zs = roof + mm("SkirtDepth")
    chamfer(comp, body, zs, mm("SkirtID") / 2, "0.8 mm").name = "Skirt lead-in"
    chamfer(comp, body, zs, mm("CollarOD") / 2, "0.4 mm").name = "Skirt outer chamfer"


def build_A1(comp, gauge=False):
    if gauge:
        f = disc(comp, None, "CollarOD", "GaugeCollar", NEW); f.name = "Roof"
        body = f.bodies.item(0)
        skirt(comp, body, "GaugeCollar")
        disc(comp, "GaugeCollar", "SpigotOD_Base", "GaugeSpigot", JOIN, taper="-SpigotTaper",
             body=body).name = "Spigot"
        disc(comp, None, "SpigotBore", "GaugeCollar + GaugeSpigot", CUT, body=body).name = "Bore"
        skirt_chamfers(comp, body, mm("GaugeCollar"))
        body.name = "T2 spigot + skirt gauge"
        return body
    f = disc(comp, None, "CollarOD", "CollarHeight", NEW); f.name = "Body"
    body = f.bodies.item(0)
    skirt(comp, body, "CollarHeight")
    disc(comp, "CollarHeight", "SpigotOD_Base", "SpigotLength", JOIN, taper="-SpigotTaper",
         body=body).name = "Spigot"
    disc(comp, None, "SpigotBore", "CollarHeight + SpigotLength", CUT, body=body).name = "Bore"
    skirt_chamfers(comp, body, mm("CollarHeight"))
    disc(comp, None, "SocketID", "SocketDepth", CUT, body=body).name = "Socket"
    disc(comp, "SocketDepth", "SocketID", "(SocketID - SpigotBore) / 2", CUT, taper="-45 deg",
         body=body).name = "Socket 45deg seat"
    # snap ridge (values at run time)
    ridge = mm("SnapRidge")
    if ridge > 0:
        # roof sits SkirtClear above the nozzle's long edge; sleeve end is NozzleSleeve below that edge
        zc, L, s = mm("CollarHeight"), mm("SpigotLength"), mm("SkirtClear") + mm("NozzleSleeve")
        r0, r1 = mm("SpigotOD_Base") / 2, mm("SpigotOD_Tip") / 2
        R = lambda d: r0 + (r1 - r0) * d / L
        a, pk, b = s + 0.8, s + 1.3, s + 2.8
        sk = polygon_sketch(comp, comp.xZConstructionPlane, [
            (R(a) - 0.5, zc + a), (R(a), zc + a), (R(pk) + ridge, zc + pk),
            (R(b), zc + b), (R(b) - 0.5, zc + b)], model_xz=True)
        sk.name = "Snap ridge"
        rv = comp.features.revolveFeatures
        inp = rv.createInput(sk.profiles.item(0), comp.zConstructionAxis, JOIN)
        inp.setAngleExtent(False, V("360 deg"))
        inp.participantBodies = [body]
        rv.add(inp).name = "Snap ridge"
    ztop = mm("CollarHeight") + mm("SpigotLength")
    chamfer(comp, body, ztop, mm("SpigotOD_Tip") / 2, "0.6 mm").name = "Tip chamfer"
    chamfer(comp, body, 0, mm("SocketID") / 2, "0.5 mm").name = "Socket entry chamfer"
    body.name = "A1 rear piece"
    return body


def build_A2(comp, rib_h=None, mark=0, od=None):
    od_e = ("%.3f mm" % od) if od else "CapOD"
    f = disc(comp, None, od_e, "CapHeight", NEW); f.name = "Cap outer"
    body = f.bodies.item(0)
    disc(comp, "CapHeight", "CapSleeveID", "CapDepth", CUT, neg=True, body=body).name = "Sleeve"
    disc(comp, None, "CapSleeveID - 2 * LedgeWidth", "LedgeThick", CUT, body=body).name = "Ledge hole"
    # spokes (values at run time)
    rl = mm("CapSleeveID") / 2 - mm("LedgeWidth")
    L, w = rl + 1.2, mm("SpokeWidth") / 2
    sk = comp.sketches.add(comp.xYConstructionPlane); sk.name = "Spokes"
    rects = sk.sketchCurves.sketchLines
    rects.addCenterPointRectangle(P3(0, 0, 0), P3(L / 10, w / 10, 0))
    rects.addCenterPointRectangle(P3(0, 0, 0), P3(w / 10, L / 10, 0))
    profs = adsk.core.ObjectCollection.create()
    for p in sk.profiles:
        profs.add(p)
    extrude(comp, profs, "LedgeThick", JOIN, bodies=[body]).name = "Spokes"
    # grip ribs: CapRibCount x CapRibWidth wide, evenly spaced (values at run time)
    rs = mm("CapSleeveID") / 2
    h = rib_h if rib_h is not None else mm("CapRibHeight")
    nr, hwid = int(round(mm("CapRibCount"))), mm("CapRibWidth") / 2
    pl = plane(comp, "LedgeThick")
    sk = comp.sketches.add(pl); sk.name = "Grip ribs"
    for k in range(nr):
        a = math.radians(30 + 360.0 / nr * k)
        u = (math.cos(a), math.sin(a)); v = (-u[1], u[0])
        pts = []
        for rad, tan in ((rs - h, -hwid), (rs + 0.4, -hwid), (rs + 0.4, hwid), (rs - h, hwid)):
            pts.append(P3((rad * u[0] + tan * v[0]) / 10, (rad * u[1] + tan * v[1]) / 10, 0))
        for i in range(4):
            sk.sketchCurves.sketchLines.addByTwoPoints(pts[i], pts[(i + 1) % 4])
    profs = adsk.core.ObjectCollection.create()
    for p in sk.profiles:
        profs.add(p)
    extrude(comp, profs, "CapDepth - 1 mm", JOIN, bodies=[body]).name = "Grip ribs"
    H = mm("CapHeight")
    chamfer(comp, body, H, mm("CapSleeveID") / 2, "0.6 mm").name = "Entry chamfer"
    chamfer(comp, body, H, (od if od else mm("CapOD")) / 2, "0.4 mm").name = "Outer chamfer"
    if mark:
        # ID notches: short (2 mm) slots at the top outside edge, so they can't leak air in the socket
        ro = (od if od else mm("CapOD")) / 2
        sk = comp.sketches.add(plane(comp, "CapHeight")); sk.name = "ID notches"
        for k in range(mark):
            a = math.radians(25 * k)
            u = (math.cos(a), math.sin(a)); v = (-u[1], u[0])
            pts = [P3(((ro + dr) * u[0] + t * v[0]) / 10, ((ro + dr) * u[1] + t * v[1]) / 10, 0)
                   for dr, t in ((-0.6, -0.6), (1, -0.6), (1, 0.6), (-0.6, 0.6))]
            for i in range(4):
                sk.sketchCurves.sketchLines.addByTwoPoints(pts[i], pts[(i + 1) % 4])
        profs = adsk.core.ObjectCollection.create()
        for p in sk.profiles:
            profs.add(p)
        extrude(comp, profs, "2 mm", CUT, neg=True, bodies=[body]).name = "ID notches"
    body.name = "A2 screen cap"
    return body


def build_A3(comp, test_ring=False):
    if test_ring:
        f = disc(comp, None, "ThreadOD", "T1Floor + FrontThreadLen", NEW); f.name = "Ring"
        body = f.bodies.item(0)
        disc(comp, None, "BoreD", "T1Floor", CUT, body=body).name = "Bore"
        disc(comp, "T1Floor", "ThreadRootD", "FrontThreadLen", CUT, body=body).name = "Thread groove"
        thread(comp, body, "T1Floor")
        trim_top_and_leadin(comp, body, "T1Floor + FrontThreadLen")
        body.name = "T1 thread test ring"
        return body
    f = disc(comp, None, "RimOD", "RimHeight", NEW)
    f.name = "Cap rim"
    body = f.bodies.item(0)
    disc(comp, "RimHeight", "FunnelMouthD - 2 * RimHeight * tan(FunnelHalfAngle) + 2 * Wall",
         "FunnelLen - RimHeight", JOIN, taper="-FunnelHalfAngle", body=body).name = "Funnel outer"
    disc(comp, "FunnelLen", "BoreD + 2 * Wall", "IntakeLength", JOIN, body=body).name = "Intake outer"
    disc(comp, "FunnelLen + IntakeLength", "BoreD + 2 * Wall", "(ThreadOD - BoreD) / 2 - Wall", JOIN,
         taper="45 deg", body=body).name = "45deg cone"
    disc(comp, "A3ShoulderZ", "ThreadOD", "FrontThreadLen", JOIN, body=body).name = "Thread housing"
    disc(comp, None, "FunnelMouthD", "FunnelLen", CUT, taper="-FunnelHalfAngle", body=body).name = "Funnel"
    disc(comp, None, "BoreD", "A3ShoulderZ", CUT, body=body).name = "Intake bore"
    disc(comp, "A3ShoulderZ", "ThreadRootD", "FrontThreadLen", CUT, body=body).name = "Thread groove"
    thread(comp, body, "A3ShoulderZ")
    trim_top_and_leadin(comp, body, "A3ShoulderZ + FrontThreadLen")
    # no chamfers on the funnel-mouth face: it is the only part touching the print plate, and the
    # full 2.2 mm ring is needed for grip (with both chamfers, the 1.2 mm ring came loose mid-print).
    # The funnel cap has its own entry chamfer.
    body.name = "A3 front piece"
    return body


def build_cup(comp, bore_expr, depth_expr, rib_h=None, name="cap"):
    """Push-on cap, printed closed end down. rib_h: grip-rib height (None = plain bore)."""
    f = disc(comp, None, "%s + 2 * CupWall" % bore_expr, "CupFloor + %s" % depth_expr, NEW)
    f.name = "Cup"
    body = f.bodies.item(0)
    top = "CupFloor + %s" % depth_expr
    disc(comp, top, bore_expr, depth_expr, CUT, neg=True, body=body).name = "Bore"
    if rib_h:
        rb = mm_expr(bore_expr) / 2
        nr, hwid = int(round(mm("CapRibCount"))), mm("CapRibWidth") / 2
        sk = comp.sketches.add(plane(comp, "CupFloor")); sk.name = "Grip ribs"
        for k in range(nr):
            a = math.radians(30 + 360.0 / nr * k)
            u = (math.cos(a), math.sin(a)); v = (-u[1], u[0])
            pts = [P3(((rb + dr) * u[0] + t * v[0]) / 10, ((rb + dr) * u[1] + t * v[1]) / 10, 0)
                   for dr, t in ((-rib_h, -hwid), (0.4, -hwid), (0.4, hwid), (-rib_h, hwid))]
            for i in range(4):
                sk.sketchCurves.sketchLines.addByTwoPoints(pts[i], pts[(i + 1) % 4])
        profs = adsk.core.ObjectCollection.create()
        for p in sk.profiles:
            profs.add(p)
        extrude(comp, profs, "%s - 1 mm" % depth_expr, JOIN, bodies=[body]).name = "Grip ribs"
    ztop = mm_expr(top)
    chamfer(comp, body, ztop, mm_expr(bore_expr) / 2, "0.6 mm").name = "Entry chamfer"
    chamfer(comp, body, ztop, mm_expr(bore_expr) / 2 + mm("CupWall"), "0.4 mm").name = "Outer chamfer"
    body.name = name
    return body


def mm_expr(expr):
    """evaluate a length expression (in mm) using the design's parameters"""
    return des.unitsManager.evaluateExpression(expr, "mm") * 10


def run(_context: str):
    global des
    app = adsk.core.Application.get()
    app.documents.add(adsk.core.DocumentTypes.FusionDesignDocumentType)
    des = adsk.fusion.Design.cast(app.activeProduct)
    des.designType = adsk.fusion.DesignTypes.ParametricDesignType
    des.fusionUnitsManager.distanceDisplayUnits = adsk.fusion.DistanceUnits.MillimeterDistanceUnits
    for n, e, u, c in PARAMS:
        des.userParameters.add(n, V(e), u, c)
    out = {}
    out["A1"] = build_A1(new_comp("A1 rear piece", 0))
    out["A2"] = build_A2(new_comp("A2 screen cap", 60))
    out["A3"] = build_A3(new_comp("A3 front piece", 120))
    out["T1"] = build_A3(new_comp("T1 thread test ring", 180), test_ring=True)
    out["T2"] = build_A1(new_comp("T2 spigot gauge", 240), gauge=True)
    # caps are PLA-on-PLA push fits with gentle ribs (round 6: bore +0.6, ribs 0.35 -> 0.1 mm squeeze)
    out["C1"] = build_cup(new_comp("C1 funnel cap", 300), "(RimOD + CupRibGap)", "RimHeight",
                          rib_h=mm("CupRibHeight"), name="C1 funnel cap")
    out["C2"] = build_cup(new_comp("C2 screen-end cap", 360), "(CapOD + CupRibGap)", "EndCapDepth",
                          rib_h=mm("CupRibHeight"), name="C2 screen-end cap")
    for k, b in out.items():
        bb = b.boundingBox
        print("%s  vol %.0f mm3  size %.1f x %.1f x %.1f mm  faces %d" % (
            b.name, b.physicalProperties.volume * 1000,
            (bb.maxPoint.x - bb.minPoint.x) * 10, (bb.maxPoint.y - bb.minPoint.y) * 10,
            (bb.maxPoint.z - bb.minPoint.z) * 10, b.faces.count))
