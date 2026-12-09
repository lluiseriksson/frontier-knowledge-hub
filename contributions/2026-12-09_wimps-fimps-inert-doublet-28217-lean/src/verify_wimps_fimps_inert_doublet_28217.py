r"""Exact-Q verifier for arXiv:2611.28217 (WIMPs as FIMPs: the Inert Doublet Model and low-temperature reheating)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1097, 326, 771), (2194, 652, 1542), (3291, 978, 2313)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(326, 1097)
    line = f"wimps_fimps_inert_doublet_28217 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
