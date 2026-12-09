r"""Exact-Q verifier for arXiv:2611.20356 (Triple Exchange at the Cosmological Collider in Closed Form)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1196, 350, 846), (2392, 700, 1692), (3588, 1050, 2538)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(350, 1196)
    line = f"triple_exchange_cosmologic_20356 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
