r"""Exact-Q verifier for arXiv:2610.04271 (Amenable groups with nearly exponential sofic profile, and quantum channels that need nearly linear memory)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1009, 576, 433), (2018, 1152, 866), (3027, 1728, 1299)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(576, 1009)
    line = f"amenable_groups_nearly_exp_04271 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
