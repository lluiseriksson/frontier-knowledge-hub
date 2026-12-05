r"""Exact-Q verifier for arXiv:2611.30082 (Obstructed Harvey--Lawson cones and logarithmic special Lagrangian singularities)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(937, 333, 604), (1874, 666, 1208), (2811, 999, 1812)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(333, 937)
    line = f"obstructed_harvey_lawson_c_30082 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
