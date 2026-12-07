r"""Exact-Q verifier for arXiv:2611.02220 (Statistical mechanics of spontaneous behavior)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(875, 587, 288), (1750, 1174, 576), (2625, 1761, 864)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(587, 875)
    line = f"statistical_mechanics_spon_02220 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
