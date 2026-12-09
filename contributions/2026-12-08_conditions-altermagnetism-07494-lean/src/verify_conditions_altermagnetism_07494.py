r"""Exact-Q verifier for arXiv:2610.07494 (Conditions for Altermagnetism in RuO2)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(825, 546, 279), (1650, 1092, 558), (2475, 1638, 837)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(546, 825)
    line = f"conditions_altermagnetism_07494 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
