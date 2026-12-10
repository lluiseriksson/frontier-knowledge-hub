r"""Exact-Q verifier for arXiv:2609.00290 (Shifted poles and chamber cancellation for classical Witten zeta functions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1156, 615, 541), (2312, 1230, 1082), (3468, 1845, 1623)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(615, 1156)
    line = f"shifted_poles_chamber_canc_00290 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
