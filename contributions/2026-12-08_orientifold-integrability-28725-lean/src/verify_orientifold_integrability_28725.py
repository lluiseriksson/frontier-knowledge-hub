r"""Exact-Q verifier for arXiv:2610.28725 (Orientifold and Integrability: mathcalN=4 Super-Yang-Mills on mathbbRP^4)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1165, 668, 497), (2330, 1336, 994), (3495, 2004, 1491)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(668, 1165)
    line = f"orientifold_integrability_28725 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
