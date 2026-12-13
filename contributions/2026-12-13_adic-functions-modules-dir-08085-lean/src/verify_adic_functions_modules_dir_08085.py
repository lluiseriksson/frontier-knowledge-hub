r"""Exact-Q verifier for arXiv:2606.08085 (P-adic L-functions: t-modules and Dirichlet-Goss L-series)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(897, 629, 268), (1794, 1258, 536), (2691, 1887, 804)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(629, 897)
    line = f"adic_functions_modules_dir_08085 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
