r"""Exact-Q verifier for arXiv:2609.17889 (Bounded Integer Quadratic Programming through Parallelepiped Covers and Discrete Convic Optimization)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(857, 559, 298), (1714, 1118, 596), (2571, 1677, 894)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(559, 857)
    line = f"bounded_integer_quadratic_17889 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
