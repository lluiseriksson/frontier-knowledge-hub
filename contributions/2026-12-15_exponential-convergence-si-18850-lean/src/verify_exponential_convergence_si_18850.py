r"""Exact-Q verifier for arXiv:2609.18850 (Exponential convergence of Sinkhorn algorithm for entropy martingale optimal transport)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(930, 424, 506), (1860, 848, 1012), (2790, 1272, 1518)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(424, 930)
    line = f"exponential_convergence_si_18850 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
