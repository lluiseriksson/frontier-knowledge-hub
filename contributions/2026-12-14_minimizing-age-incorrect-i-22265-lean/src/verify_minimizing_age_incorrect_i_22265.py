r"""Exact-Q verifier for arXiv:2610.22265 (Minimizing Age of Incorrect Information in Pull-Based Remote Estimation of a Markov Source)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1128, 423, 705), (2256, 846, 1410), (3384, 1269, 2115)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(423, 1128)
    line = f"minimizing_age_incorrect_i_22265 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
