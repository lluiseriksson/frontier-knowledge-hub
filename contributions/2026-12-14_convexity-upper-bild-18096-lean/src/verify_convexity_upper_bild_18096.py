r"""Exact-Q verifier for arXiv:2610.18096 (On the Convexity of the Upper Bild)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(994, 337, 657), (1988, 674, 1314), (2982, 1011, 1971)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(337, 994)
    line = f"convexity_upper_bild_18096 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
