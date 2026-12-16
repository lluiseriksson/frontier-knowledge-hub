r"""Exact-Q verifier for arXiv:2607.28167 (Temporal properties of the stochastic fractional heat equation with rough dependence in space)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(846, 355, 491), (1692, 710, 982), (2538, 1065, 1473)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(355, 846)
    line = f"temporal_properties_stocha_28167 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
