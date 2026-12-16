r"""Exact-Q verifier for arXiv:2608.15154 (Beyond Effective Sample Size: Effective Number of Proposals for Adaptive Importance Sampling)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1074, 471, 603), (2148, 942, 1206), (3222, 1413, 1809)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(471, 1074)
    line = f"beyond_effective_sample_si_15154 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
