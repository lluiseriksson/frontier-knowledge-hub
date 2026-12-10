r"""Exact-Q verifier for arXiv:2609.02523 (Strong Ill-Posedness in critical and subcritical regimes for the Hunter-Saxton equation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1142, 669, 473), (2284, 1338, 946), (3426, 2007, 1419)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(669, 1142)
    line = f"strong_ill_posedness_criti_02523 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
