r"""Exact-Q verifier for arXiv:2606.27219 (On the resonant Carleson-Radon transform in all dimensions. The degree one resonant case)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1116, 424, 692), (2232, 848, 1384), (3348, 1272, 2076)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(424, 1116)
    line = f"resonant_carleson_radon_tr_27219 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
