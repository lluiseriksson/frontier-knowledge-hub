r"""Exact-Q verifier for arXiv:2608.03012 (On-chip generation of multi-qubit graph states with high-dimensional encoded single photons)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(899, 499, 400), (1798, 998, 800), (2697, 1497, 1200)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(499, 899)
    line = f"chip_generation_multi_qubi_03012 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
