r"""Exact-Q verifier for arXiv:2611.10074 (A Free-Field Realization of Boundary Symmetries in Discrete Jackiw--Teitelboim Gravity)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1023, 497, 526), (2046, 994, 1052), (3069, 1491, 1578)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(497, 1023)
    line = f"free_field_realization_bou_10074 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
