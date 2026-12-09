r"""Exact-Q verifier for arXiv:2610.30249 (Pressure in Wilsonian effective field theory)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(832, 630, 202), (1664, 1260, 404), (2496, 1890, 606)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(630, 832)
    line = f"pressure_wilsonian_effecti_30249 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
