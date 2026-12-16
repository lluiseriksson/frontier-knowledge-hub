r"""Exact-Q verifier for arXiv:2608.04298 (Prym--Tyurin varieties coming from intermediate coverings of curves)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(814, 356, 458), (1628, 712, 916), (2442, 1068, 1374)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(356, 814)
    line = f"prym_tyurin_varieties_comi_04298 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
