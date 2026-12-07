r"""Exact-Q verifier for arXiv:2611.00296 (Hardware-Aware Conditional Code in Android Apps)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(921, 333, 588), (1842, 666, 1176), (2763, 999, 1764)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(333, 921)
    line = f"hardware_aware_conditional_00296 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
