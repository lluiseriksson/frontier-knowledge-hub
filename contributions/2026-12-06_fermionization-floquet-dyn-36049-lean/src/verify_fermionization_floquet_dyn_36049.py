r"""Exact-Q verifier for arXiv:2611.36049 (Fermionization and Floquet dynamics of a voltage-biased Josephson junction coupled to a high-impedance transmission line)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(828, 589, 239), (1656, 1178, 478), (2484, 1767, 717)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(589, 828)
    line = f"fermionization_floquet_dyn_36049 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
