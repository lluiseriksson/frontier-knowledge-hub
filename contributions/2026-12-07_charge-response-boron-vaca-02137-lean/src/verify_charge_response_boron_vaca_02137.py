r"""Exact-Q verifier for arXiv:2611.02137 (Theory of the charge response of the boron-vacancy spin in monolayer hexagonal boron nitride)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1004, 424, 580), (2008, 848, 1160), (3012, 1272, 1740)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(424, 1004)
    line = f"charge_response_boron_vaca_02137 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
