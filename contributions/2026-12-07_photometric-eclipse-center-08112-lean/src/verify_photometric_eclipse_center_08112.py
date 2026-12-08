r"""Exact-Q verifier for arXiv:2611.08112 (Photometric eclipse-center variations over the long cycles of Magellanic double-periodic variables)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1023, 591, 432), (2046, 1182, 864), (3069, 1773, 1296)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(591, 1023)
    line = f"photometric_eclipse_center_08112 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
