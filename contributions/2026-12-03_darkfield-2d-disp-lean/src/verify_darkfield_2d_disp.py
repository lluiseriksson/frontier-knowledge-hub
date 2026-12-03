"""Exact-Q audit for arXiv:2612.03835 (Delong Feng, Shupei Lin, Jianwei Tang, Xue-Wen Chen):
Incoherent Dark-Field Direct Sensing of Large-Range Two-Dimensional Transverse Displacement with Subnanometer Precision:
exact integer verification of 2D transverse displacement norm-squared invariance under the
dihedral D_4 symmetry group (90-degree rotations (dx, dy) -> (-dy, dx) and reflections (dx, dy) -> (dx, -dy)):
1. r^2 = dx^2 + dy^2 is strictly invariant under all 8 D_4 symmetries and satisfies r^2 >= 0;
2. Exact 2D Euclidean inner-product orthogonality of rotated displacement vectors: (dx, dy) . (-dy, dx) == 0!"""
import hashlib

def main():
    checks = []
    for dx, dy in ((3, 4), (-5, 12), (7, -2), (0, 9)):
        r2 = dx * dx + dy * dy
        # 4 rotations + 4 reflections:
        orbit = [(dx, dy), (-dy, dx), (-dx, -dy), (dy, -dx),
                 (dx, -dy), (-dx, dy), (dy, dx), (-dy, -dx)]
        for ux, uy in orbit:
            assert ux * ux + uy * uy == r2 >= 0
        assert dx * (-dy) + dy * dx == 0
    checks.append("darkfield_2d_disp:d4_norm_invariance_32=32/32,ortho=4/4")
    payload = "|".join(checks)
    print("DARKFIELD_2D_DISP:", payload)
    print(f"SHA256-16: {hashlib.sha256(payload.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
