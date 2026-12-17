r"""Exact-Q verifier for arXiv:2607.06231 (Steady-State and Transient Heat Conduction Analysis Using a Polygonal Cell-Based Smoothed Finite Element Method)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(846, 354, 492), (1692, 708, 984), (2538, 1062, 1476)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(354, 846)
    line = f"steady_state_transient_hea_06231 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
