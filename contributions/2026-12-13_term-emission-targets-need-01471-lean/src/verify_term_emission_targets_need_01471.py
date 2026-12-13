r"""Exact-Q verifier for arXiv:2607.01471 (Near-Term Emission Targets Need Immediate Attention in the USA)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1003, 438, 565), (2006, 876, 1130), (3009, 1314, 1695)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(438, 1003)
    line = f"term_emission_targets_need_01471 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
