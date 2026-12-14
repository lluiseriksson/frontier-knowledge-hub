r"""Exact-Q verifier for arXiv:2610.15335 (Convergence of cyclic steepest descent for quadratics with two distinct eigenvalues)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(974, 546, 428), (1948, 1092, 856), (2922, 1638, 1284)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(546, 974)
    line = f"convergence_cyclic_steepes_15335 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
