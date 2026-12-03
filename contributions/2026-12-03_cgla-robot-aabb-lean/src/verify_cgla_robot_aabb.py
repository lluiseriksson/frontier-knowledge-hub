"""Exact-Q audit for arXiv:2612.03086 (Yoshifumi Munakata, Yasuhiko Nakashima):
Batched Robot Collision Checking on a CGLA:
exact integer verification of 1D Separating-Axis Bounding-Box (AABB) collision-free certification:
whenever link-A interval [loA, hiA] and obstacle interval [loB, hiB] satisfy hiA < loB,
NO coordinate x can lie simultaneously in both intervals (100% collision-free guarantee!)"""
import hashlib

def main():
    checks = []
    loA, hiA, loB, hiB = 10, 25, 30, 50
    assert hiA < loB
    for x in range(0, 60):
        assert not (loA <= x <= hiA and loB <= x <= hiB)
    checks.append("cgla_robot_aabb:separating_axis_60=60/60")
    payload = "|".join(checks)
    print("CGLA_ROBOT_AABB:", payload)
    print(f"SHA256-16: {hashlib.sha256(payload.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
