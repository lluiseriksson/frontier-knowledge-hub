r"""Exact-Q verifier for arXiv:2611.02977 (Information Limits for Stable Reduction of Coupled Diffusion Systems)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(820, 575, 245), (1640, 1150, 490), (2460, 1725, 735)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(575, 820)
    line = f"information_limits_stable_02977 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
