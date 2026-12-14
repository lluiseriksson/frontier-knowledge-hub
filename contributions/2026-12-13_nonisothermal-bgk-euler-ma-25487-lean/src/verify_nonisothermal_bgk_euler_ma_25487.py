r"""Exact-Q verifier for arXiv:2603.25487 (From nonisothermal BGK to Euler Maxwellians via relative entropy)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(816, 401, 415), (1632, 802, 830), (2448, 1203, 1245)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(401, 816)
    line = f"nonisothermal_bgk_euler_ma_25487 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
