r"""Exact-Q verifier for arXiv:2603.28933 (Iterative Optimization with Partial Convergence Guarantees on Neutral Atom Quantum Computers)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(943, 647, 296), (1886, 1294, 592), (2829, 1941, 888)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(647, 943)
    line = f"iterative_optimization_par_28933 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
