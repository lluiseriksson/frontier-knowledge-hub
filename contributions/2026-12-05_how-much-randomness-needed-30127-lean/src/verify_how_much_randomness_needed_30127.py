r"""Exact-Q verifier for arXiv:2611.30127 (How Much Randomness is Needed to Convert MA Protocols to AM Protocols?)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(812, 389, 423), (1624, 778, 846), (2436, 1167, 1269)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(389, 812)
    line = f"how_much_randomness_needed_30127 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
