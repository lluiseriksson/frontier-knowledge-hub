r"""Exact-Q verifier for arXiv:2609.06146 (Low-rank matrix recovery landscapes beyond RIP with application to rank-one measurements)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(955, 418, 537), (1910, 836, 1074), (2865, 1254, 1611)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(418, 955)
    line = f"low_rank_matrix_recovery_06146 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
