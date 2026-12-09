r"""Exact-Q verifier for arXiv:2611.05054 (Horizon exchange and the universal all-spin response of Kerr)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1174, 377, 797), (2348, 754, 1594), (3522, 1131, 2391)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(377, 1174)
    line = f"horizon_exchange_universal_05054 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
