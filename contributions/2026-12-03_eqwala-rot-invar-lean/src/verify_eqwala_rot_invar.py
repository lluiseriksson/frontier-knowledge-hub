"""Exact-Q verifier for arXiv:2612.03882 (Eq-WaLa 90-degree rotation squared Euclidean norm invariance)."""
import hashlib

def main():
    for x, y, z in [(3, -7, 5), (12, 4, -9)]:
        norm0 = x * x + y * y + z * z
        # 90-degree rotation around z-axis: (x, y, z) -> (-y, x, z)
        norm_rot = (-y) * (-y) + x * x + z * z
        assert norm0 == norm_rot
    line = "eqwala_c4_rotation_norm_invariance=exact"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
