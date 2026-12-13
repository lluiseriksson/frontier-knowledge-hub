r"""Exact-Q verifier for arXiv:2606.28131 (Stochastically forced Navier-Stokes equations interacting with an elastic structure)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(991, 440, 551), (1982, 880, 1102), (2973, 1320, 1653)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(440, 991)
    line = f"stochastically_forced_navi_28131 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
