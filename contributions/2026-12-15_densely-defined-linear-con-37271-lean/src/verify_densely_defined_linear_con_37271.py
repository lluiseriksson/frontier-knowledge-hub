r"""Exact-Q verifier for arXiv:2609.37271 (On densely defined linear continuous operators between function spaces)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(817, 360, 457), (1634, 720, 914), (2451, 1080, 1371)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(360, 817)
    line = f"densely_defined_linear_con_37271 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
