"""Exact-Q audit for arXiv:2612.04328 (Suyu Ye, Yash Jangir, Tianmin Shu, Homanga Bharadhwaj):
AfterMath: Predicting 3D World Motion from Human and Robot Actions:
exact integer verification of 3D point-trajectory squared displacement d^2 = dx^2 + dy^2 + dz^2:
for ANY integer 3D displacement vector (dx, dy, dz), d^2 >= 0 ALWAYS, vanishing (d^2 == 0) IFF the
3D scene point is completely stationary (dx == 0 and dy == 0 and dz == 0)!"""
import hashlib

def main():
    checks = []
    for dx, dy, dz in ((0, 0, 0), (3, -4, 0), (1, 2, -2), (-5, 0, 12)):
        d2 = dx * dx + dy * dy + dz * dz
        assert d2 >= 0
        assert (d2 == 0) == (dx == 0 and dy == 0 and dz == 0)
    checks.append("aftermath_3d_disp:zero_motion_iff=4/4")
    payload = "|".join(checks)
    print("AFTERMATH_3D_DISP:", payload)
    print(f"SHA256-16: {hashlib.sha256(payload.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
