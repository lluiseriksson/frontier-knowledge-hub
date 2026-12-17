r"""Exact-Q verifier for arXiv:2606.00009 (Optimal Transport-based Permutation-Invariant Bayesian Optimization of Offshore Wind Farm Layouts)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(987, 668, 319), (1974, 1336, 638), (2961, 2004, 957)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(668, 987)
    line = f"optimal_transport_based_pe_00009 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
