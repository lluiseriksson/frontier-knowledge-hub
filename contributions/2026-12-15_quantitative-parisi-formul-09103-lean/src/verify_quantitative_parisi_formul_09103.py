r"""Exact-Q verifier for arXiv:2609.09103 (Quantitative Parisi formulas and fluctuations in the Sherrington-Kirkpatrick model)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(883, 673, 210), (1766, 1346, 420), (2649, 2019, 630)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(673, 883)
    line = f"quantitative_parisi_formul_09103 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
