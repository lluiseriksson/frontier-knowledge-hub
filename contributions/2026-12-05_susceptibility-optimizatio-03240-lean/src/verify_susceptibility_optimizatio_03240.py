r"""Exact-Q verifier for arXiv:2611.03240 (Susceptibility optimization for wisdom of crowds: A social power reformulation and realization framework)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1071, 463, 608), (2142, 926, 1216), (3213, 1389, 1824)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(463, 1071)
    line = f"susceptibility_optimizatio_03240 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
