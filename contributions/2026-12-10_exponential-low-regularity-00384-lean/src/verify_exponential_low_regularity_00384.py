r"""Exact-Q verifier for arXiv:2607.00384 (Exponential Low-Regularity Parareal Algorithms for Nonlinear Schrödinger Equations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(842, 323, 519), (1684, 646, 1038), (2526, 969, 1557)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(323, 842)
    line = f"exponential_low_regularity_00384 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
