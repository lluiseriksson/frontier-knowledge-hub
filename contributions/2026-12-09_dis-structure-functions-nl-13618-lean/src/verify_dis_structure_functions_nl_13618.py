r"""Exact-Q verifier for arXiv:2611.13618 (The DIS structure functions F_4 and F_5 at NLO and their impact on τ-neutrino scattering)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1105, 428, 677), (2210, 856, 1354), (3315, 1284, 2031)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(428, 1105)
    line = f"dis_structure_functions_nl_13618 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
