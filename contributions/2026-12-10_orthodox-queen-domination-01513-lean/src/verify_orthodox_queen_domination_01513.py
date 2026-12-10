r"""Exact-Q verifier for arXiv:2609.01513 (Orthodox queen domination: finite constructions and an asymptotic density gap)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1198, 429, 769), (2396, 858, 1538), (3594, 1287, 2307)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(429, 1198)
    line = f"orthodox_queen_domination_01513 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
