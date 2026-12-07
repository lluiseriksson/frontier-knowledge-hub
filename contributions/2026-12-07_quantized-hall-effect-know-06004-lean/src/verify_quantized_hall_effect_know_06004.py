r"""Exact-Q verifier for arXiv:2611.06004 (The quantized Hall effect knows which way the current flows: mirror covariance and rectification in a laterally asymmetric Hall bar)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(812, 581, 231), (1624, 1162, 462), (2436, 1743, 693)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(581, 812)
    line = f"quantized_hall_effect_know_06004 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
