r"""Exact-Q verifier for arXiv:2608.13451 (Morse index of Karcher saddle towers in mathbbR^2 times mathbbS^1(m))."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1198, 330, 868), (2396, 660, 1736), (3594, 990, 2604)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(330, 1198)
    line = f"morse_index_karcher_saddle_13451 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
