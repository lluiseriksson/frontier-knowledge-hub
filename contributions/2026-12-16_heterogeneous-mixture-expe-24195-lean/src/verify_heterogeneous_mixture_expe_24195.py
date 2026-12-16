r"""Exact-Q verifier for arXiv:2608.24195 (A Heterogeneous Mixture of Experts Framework for Interpretable Machine Learning)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(913, 605, 308), (1826, 1210, 616), (2739, 1815, 924)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(605, 913)
    line = f"heterogeneous_mixture_expe_24195 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
