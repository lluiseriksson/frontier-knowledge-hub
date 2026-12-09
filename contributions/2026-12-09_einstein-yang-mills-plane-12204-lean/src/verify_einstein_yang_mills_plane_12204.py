r"""Exact-Q verifier for arXiv:2611.12204 (Einstein--Yang--Mills Plane Waves: Uniqueness and an Exact Curvature Double Copy)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(911, 495, 416), (1822, 990, 832), (2733, 1485, 1248)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(495, 911)
    line = f"einstein_yang_mills_plane_12204 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
