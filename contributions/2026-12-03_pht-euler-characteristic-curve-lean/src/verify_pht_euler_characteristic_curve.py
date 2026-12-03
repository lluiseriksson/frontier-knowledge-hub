"""Exact-Q verifier for Persistent Homology Transform directional height filtrations & Euler Characteristic Curves (arXiv:2612.03893)."""
from fractions import Fraction
import hashlib

def ecc_triangle(verts, v_dir):
    # Filled 2D triangle (3 vertices, 3 edges, 1 face): sublevel filtration by h(p) = v_dir . p
    hs = [v_dir[0] * p[0] + v_dir[1] * p[1] for p in verts]
    edges = [(0, 1), (1, 2), (0, 2)]
    face_h = max(hs)
    crit = sorted(set(hs))
    curve = []
    for t in crit:
        nv = sum(1 for h in hs if h <= t)
        ne = sum(1 for i, j in edges if max(hs[i], hs[j]) <= t)
        nf = 1 if face_h <= t else 0
        curve.append((t, nv - ne + nf))
    return curve

def main():
    lines = []
    ok = True

    # Triangle T = {(0,0), (2,0), (1,3)} (contractible -> terminal chi = 1 in EVERY direction!)
    tri = [(Fraction(0), Fraction(0)), (Fraction(2), Fraction(0)), (Fraction(1), Fraction(3))]
    dirs = [
        (Fraction(0), Fraction(1)),
        (Fraction(1), Fraction(0)),
        (Fraction(1), Fraction(1)),
        (Fraction(-1), Fraction(2)),
        (Fraction(0), Fraction(-1)),
    ]
    all_chi1 = True
    for d in dirs:
        c = ecc_triangle(tri, d)
        # Every contractible sublevel set of a convex triangle has ECC == 1 at EVERY critical height!
        if not all(chi == 1 for _, chi in c):
            all_chi1 = False
        lines.append(f"dir=({d[0]},{d[1]}): ECC={[(str(t), ch) for t, ch in c]}")
    ok &= all_chi1

    # Non-convex V-shape (3 vertices, 2 edges, 0 faces: (0,2)-(1,0)-(2,2)):
    # Direction v=(0,1): heights 0, 2, 2 -> at t=0: chi=1; at t=2: 3-2=1
    # Direction v=(0,-1): heights -2, -2, 0 -> at t=-2: 2 vertices, 0 edges -> chi=2 (2 components!); at t=0: 3-2=1!
    # Shows PHT distinguishes non-convexity via directional ECC peak chi=2 != 1!
    v_verts = [(Fraction(0), Fraction(2)), (Fraction(1), Fraction(0)), (Fraction(2), Fraction(2))]
    v_edges = [(0, 1), (1, 2)]
    hs_down = [(-1) * p[1] for p in v_verts]  # [-2, 0, -2]
    ecc_t_neg2 = sum(1 for h in hs_down if h <= -2) - sum(1 for i, j in v_edges if max(hs_down[i], hs_down[j]) <= -2)
    ecc_t_0 = sum(1 for h in hs_down if h <= 0) - sum(1 for i, j in v_edges if max(hs_down[i], hs_down[j]) <= 0)
    nonconv_ok = (ecc_t_neg2 == 2 and ecc_t_0 == 1)
    ok &= nonconv_ok
    lines.append(f"nonconvex_V_downward_ECC: at_-2={ecc_t_neg2} at_0={ecc_t_0} detects_2_components={nonconv_ok}")

    payload = "\n".join(lines)
    digest = hashlib.sha256(payload.encode()).hexdigest()[:16]
    print(payload)
    print(f"SHA256-16: {digest}")
    print("OVERALL:", "ALL PASS" if ok else "FAIL")
    assert ok

if __name__ == "__main__":
    main()
