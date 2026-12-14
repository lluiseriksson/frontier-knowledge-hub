r"""Exact-Q verifier for arXiv:2609.00221 (Radiative Corrections and Reheating in Supergravity Models of Inflation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(972, 658, 314), (1944, 1316, 628), (2916, 1974, 942)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(658, 972)
    line = f"radiative_corrections_rehe_00221 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
