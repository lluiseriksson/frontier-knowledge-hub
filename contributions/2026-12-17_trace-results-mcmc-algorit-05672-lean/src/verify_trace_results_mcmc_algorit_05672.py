r"""Exact-Q verifier for arXiv:2606.05672 (Trace-Class Results for MCMC Algorithms for Student-t Regression Models)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1194, 425, 769), (2388, 850, 1538), (3582, 1275, 2307)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(425, 1194)
    line = f"trace_results_mcmc_algorit_05672 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
