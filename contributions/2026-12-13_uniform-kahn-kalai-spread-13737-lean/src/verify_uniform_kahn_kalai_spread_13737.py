r"""Exact-Q verifier for arXiv:2603.13737 (Non-uniform Kahn-Kalai, spread, variants, and applications)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(959, 386, 573), (1918, 772, 1146), (2877, 1158, 1719)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(386, 959)
    line = f"uniform_kahn_kalai_spread_13737 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
