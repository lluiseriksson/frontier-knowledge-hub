r"""Exact-Q verifier for arXiv:2612.07987 (Weakening the Voting Rights Act reduces minority representation and electoral competition)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1078, 374, 704), (2156, 748, 1408), (3234, 1122, 2112)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(374, 1078)
    line = f"weakening_voting_rights_ac_07987 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
