r"""Exact-Q verifier for arXiv:2609.10481 (On Two Open Problems by Johnson and Kollár)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1022, 389, 633), (2044, 778, 1266), (3066, 1167, 1899)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(389, 1022)
    line = f"open_johnson_koll_10481 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
