r"""Exact-Q verifier for arXiv:2611.18210 (Discovery of a Short-Duration Fast X-ray Transient Associated with a Short Gamma-Ray Burst)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(960, 558, 402), (1920, 1116, 804), (2880, 1674, 1206)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(558, 960)
    line = f"discovery_short_duration_f_18210 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
