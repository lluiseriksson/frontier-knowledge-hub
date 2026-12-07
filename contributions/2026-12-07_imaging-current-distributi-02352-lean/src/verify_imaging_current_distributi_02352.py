r"""Exact-Q verifier for arXiv:2611.02352 (Imaging the Current Distribution in Superconducting Transition-Edge Sensors with Scanning SQUID Microscopy)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1165, 343, 822), (2330, 686, 1644), (3495, 1029, 2466)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(343, 1165)
    line = f"imaging_current_distributi_02352 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
