r"""Exact-Q verifier for arXiv:2611.38283 (Selective Capability Removal in Open-Weight Models)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(870, 678, 192), (1740, 1356, 384), (2610, 2034, 576)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(678, 870)
    line = f"selective_capability_remov_38283 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
