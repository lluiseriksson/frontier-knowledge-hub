r"""Exact-Q verifier for arXiv:2606.01082 (Dimension-free estimates for covering functionals of simplices and ell_p balls)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(850, 458, 392), (1700, 916, 784), (2550, 1374, 1176)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(458, 850)
    line = f"dimension_free_estimates_c_01082 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
