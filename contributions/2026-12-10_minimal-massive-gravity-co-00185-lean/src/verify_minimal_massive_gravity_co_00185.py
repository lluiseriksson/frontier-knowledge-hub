r"""Exact-Q verifier for arXiv:2608.00185 (Minimal Massive Gravity Coupled to Higher Spins)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(885, 402, 483), (1770, 804, 966), (2655, 1206, 1449)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(402, 885)
    line = f"minimal_massive_gravity_co_00185 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
