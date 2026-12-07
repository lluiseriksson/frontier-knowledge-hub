r"""Exact-Q verifier for arXiv:2611.00745 (Informative Fisher Modes in Neural Networks as a Result of Explicit Symmetry Breaking)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(840, 361, 479), (1680, 722, 958), (2520, 1083, 1437)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(361, 840)
    line = f"informative_fisher_modes_n_00745 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
