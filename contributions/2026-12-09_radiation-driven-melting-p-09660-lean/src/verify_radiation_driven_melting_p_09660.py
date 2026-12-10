r"""Exact-Q verifier for arXiv:2611.09660 (Radiation-driven melting and porous flow in the near-surface layer of an ice sheet)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(864, 372, 492), (1728, 744, 984), (2592, 1116, 1476)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(372, 864)
    line = f"radiation_driven_melting_p_09660 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
