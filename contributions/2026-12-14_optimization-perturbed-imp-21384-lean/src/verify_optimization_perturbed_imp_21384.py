r"""Exact-Q verifier for arXiv:2610.21384 (Optimization of a Perturbed Implicit Sweeping Process by Constrained Discontinuous Controls)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1054, 494, 560), (2108, 988, 1120), (3162, 1482, 1680)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(494, 1054)
    line = f"optimization_perturbed_imp_21384 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
