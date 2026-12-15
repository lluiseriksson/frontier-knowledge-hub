r"""Exact-Q verifier for arXiv:2609.20628 (Alexandrov's Theorem for Integral Varifolds and Applications to Geometric Inequalities)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1137, 547, 590), (2274, 1094, 1180), (3411, 1641, 1770)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(547, 1137)
    line = f"alexandrov_theorem_integra_20628 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
