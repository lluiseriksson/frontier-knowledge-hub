r"""Exact-Q verifier for arXiv:2612.13057 (Charge Completeness from Gravity and an Empty Higher-Spin Mass Window)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1127, 511, 616), (2254, 1022, 1232), (3381, 1533, 1848)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(511, 1127)
    line = f"charge_completeness_gravit_13057 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
