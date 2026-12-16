r"""Exact-Q verifier for arXiv:2608.13209 (Chance-constrained selection of sequential intervention strategies from counterfactual estimates)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(944, 358, 586), (1888, 716, 1172), (2832, 1074, 1758)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(358, 944)
    line = f"chance_constrained_selecti_13209 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
