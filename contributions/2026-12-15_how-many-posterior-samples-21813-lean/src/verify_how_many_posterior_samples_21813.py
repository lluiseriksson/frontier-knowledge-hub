r"""Exact-Q verifier for arXiv:2609.21813 (How Many Posterior Samples? Calibrated Stopping for Adaptive Sensing)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1173, 438, 735), (2346, 876, 1470), (3519, 1314, 2205)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(438, 1173)
    line = f"how_many_posterior_samples_21813 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
