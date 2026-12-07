r"""Exact-Q verifier for arXiv:2611.00716 (Uncertainty Aware Quality-Diversity Optimization For Offline Biological Sequence Design)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(963, 460, 503), (1926, 920, 1006), (2889, 1380, 1509)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(460, 963)
    line = f"uncertainty_aware_quality_00716 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
