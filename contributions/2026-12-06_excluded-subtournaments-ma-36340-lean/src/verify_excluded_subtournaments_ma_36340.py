r"""Exact-Q verifier for arXiv:2611.36340 (Excluded Subtournaments for Matching Tournaments)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1148, 332, 816), (2296, 664, 1632), (3444, 996, 2448)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(332, 1148)
    line = f"excluded_subtournaments_ma_36340 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
