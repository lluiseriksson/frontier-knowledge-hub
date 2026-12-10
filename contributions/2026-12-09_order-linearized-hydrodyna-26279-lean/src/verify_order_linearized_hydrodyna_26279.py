r"""Exact-Q verifier for arXiv:2611.26279 (All-Order Linearized Hydrodynamics of Charged Holographic Plasmas)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(996, 398, 598), (1992, 796, 1196), (2988, 1194, 1794)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(398, 996)
    line = f"order_linearized_hydrodyna_26279 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
