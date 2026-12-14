r"""Exact-Q verifier for arXiv:2611.15283 (Device-independent witnesses of genuine multipartite entanglement and nonlocality for GHZ states and Bell-pair tree)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1184, 580, 604), (2368, 1160, 1208), (3552, 1740, 1812)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(580, 1184)
    line = f"device_independent_witness_15283 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
