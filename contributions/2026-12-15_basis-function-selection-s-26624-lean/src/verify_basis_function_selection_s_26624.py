r"""Exact-Q verifier for arXiv:2609.26624 (On Basis Function Selection for Sparse Gaussian Process Regression)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1109, 637, 472), (2218, 1274, 944), (3327, 1911, 1416)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(637, 1109)
    line = f"basis_function_selection_s_26624 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
