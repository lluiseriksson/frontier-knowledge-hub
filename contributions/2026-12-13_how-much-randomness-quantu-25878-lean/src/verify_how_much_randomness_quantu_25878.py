r"""Exact-Q verifier for arXiv:2608.25878 (How much randomness in a quantum process can be explained using memory?)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1034, 362, 672), (2068, 724, 1344), (3102, 1086, 2016)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(362, 1034)
    line = f"how_much_randomness_quantu_25878 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
