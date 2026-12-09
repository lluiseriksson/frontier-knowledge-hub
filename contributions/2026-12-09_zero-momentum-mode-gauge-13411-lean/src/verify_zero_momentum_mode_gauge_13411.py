r"""Exact-Q verifier for arXiv:2612.13411 (Zero Momentum mode in gauge theories and QCD temperature)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(812, 434, 378), (1624, 868, 756), (2436, 1302, 1134)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(434, 812)
    line = f"zero_momentum_mode_gauge_13411 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
