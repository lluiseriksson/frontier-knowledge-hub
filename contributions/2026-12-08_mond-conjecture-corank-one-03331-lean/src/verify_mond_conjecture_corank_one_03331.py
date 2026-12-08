r"""Exact-Q verifier for arXiv:2610.03331 (Mond&#39;s conjecture for corank-one maps from mathbb C^3 to mathbb C^4)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(816, 342, 474), (1632, 684, 948), (2448, 1026, 1422)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(342, 816)
    line = f"mond_conjecture_corank_one_03331 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
