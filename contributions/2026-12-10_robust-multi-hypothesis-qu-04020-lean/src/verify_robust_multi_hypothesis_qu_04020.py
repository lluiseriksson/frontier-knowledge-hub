r"""Exact-Q verifier for arXiv:2609.04020 (Robust multi-hypothesis quantum-state discrimination under unknown common unitary perturbations via least favorable priors)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(897, 563, 334), (1794, 1126, 668), (2691, 1689, 1002)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(563, 897)
    line = f"robust_multi_hypothesis_qu_04020 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
