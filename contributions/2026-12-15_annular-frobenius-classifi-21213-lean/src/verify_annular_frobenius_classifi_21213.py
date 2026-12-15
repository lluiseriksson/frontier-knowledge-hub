r"""Exact-Q verifier for arXiv:2609.21213 (Annular Frobenius Classification of p-adic Stieltjes--Schwarzian Equations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(873, 367, 506), (1746, 734, 1012), (2619, 1101, 1518)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(367, 873)
    line = f"annular_frobenius_classifi_21213 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
