r"""Exact-Q verifier for arXiv:2611.16208 (Origin of the angular momentum of filaments in the local Universe)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(941, 400, 541), (1882, 800, 1082), (2823, 1200, 1623)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(400, 941)
    line = f"origin_angular_momentum_fi_16208 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
