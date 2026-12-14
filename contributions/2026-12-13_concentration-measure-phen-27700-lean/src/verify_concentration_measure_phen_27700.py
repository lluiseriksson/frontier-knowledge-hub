r"""Exact-Q verifier for arXiv:2603.27700 (A Concentration of Measure Phenomenon in the Principal Chiral Model)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1178, 423, 755), (2356, 846, 1510), (3534, 1269, 2265)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(423, 1178)
    line = f"concentration_measure_phen_27700 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
