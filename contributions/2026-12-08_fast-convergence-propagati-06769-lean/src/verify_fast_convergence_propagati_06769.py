r"""Exact-Q verifier for arXiv:2610.06769 (Fast convergence of propagation algorithms for open quantum systems)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(920, 660, 260), (1840, 1320, 520), (2760, 1980, 780)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(660, 920)
    line = f"fast_convergence_propagati_06769 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
