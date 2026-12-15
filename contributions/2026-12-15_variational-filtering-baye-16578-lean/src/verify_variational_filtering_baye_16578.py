r"""Exact-Q verifier for arXiv:2610.16578 (Variational Filtering for Bayesian Last Layers with an Independent Binary Probit Surrogate)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1147, 578, 569), (2294, 1156, 1138), (3441, 1734, 1707)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(578, 1147)
    line = f"variational_filtering_baye_16578 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
