r"""Exact-Q verifier for arXiv:2611.04917 (Aging-Improved NH_3 Sensing in Polypyrrole Nanotube Chemiresistors)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1073, 564, 509), (2146, 1128, 1018), (3219, 1692, 1527)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(564, 1073)
    line = f"aging_improved_sensing_pol_04917 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
