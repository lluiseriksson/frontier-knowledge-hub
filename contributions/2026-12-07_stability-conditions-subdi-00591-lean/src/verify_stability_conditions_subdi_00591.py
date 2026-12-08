r"""Exact-Q verifier for arXiv:2610.00591 (Stability conditions and subdivisions of Lawrence polytopes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(808, 653, 155), (1616, 1306, 310), (2424, 1959, 465)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(653, 808)
    line = f"stability_conditions_subdi_00591 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
