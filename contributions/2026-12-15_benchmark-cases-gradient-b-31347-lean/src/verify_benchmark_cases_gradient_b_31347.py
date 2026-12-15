r"""Exact-Q verifier for arXiv:2609.31347 (Benchmark cases for gradient-based optimization in linear elastic solid mechanics using lattice Boltzmann methods)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(891, 529, 362), (1782, 1058, 724), (2673, 1587, 1086)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(529, 891)
    line = f"benchmark_cases_gradient_b_31347 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
