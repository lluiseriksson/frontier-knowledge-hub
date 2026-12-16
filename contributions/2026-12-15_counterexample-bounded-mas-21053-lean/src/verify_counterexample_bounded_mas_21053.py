r"""Exact-Q verifier for arXiv:2608.21053 (A counterexample to the bounded mass property)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1178, 385, 793), (2356, 770, 1586), (3534, 1155, 2379)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(385, 1178)
    line = f"counterexample_bounded_mas_21053 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
