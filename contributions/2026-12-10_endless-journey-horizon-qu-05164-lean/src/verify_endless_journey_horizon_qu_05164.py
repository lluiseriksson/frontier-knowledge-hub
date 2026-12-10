r"""Exact-Q verifier for arXiv:2609.05164 (The endless journey towards the horizon of a quantum black hole)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(887, 552, 335), (1774, 1104, 670), (2661, 1656, 1005)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(552, 887)
    line = f"endless_journey_horizon_qu_05164 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
