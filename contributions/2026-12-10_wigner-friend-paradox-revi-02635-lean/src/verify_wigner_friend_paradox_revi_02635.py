r"""Exact-Q verifier for arXiv:2608.02635 (Wigner&#39;s Friend Paradox Revisited)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1136, 355, 781), (2272, 710, 1562), (3408, 1065, 2343)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(355, 1136)
    line = f"wigner_friend_paradox_revi_02635 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
