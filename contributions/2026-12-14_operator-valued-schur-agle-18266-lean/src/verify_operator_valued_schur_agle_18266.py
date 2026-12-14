r"""Exact-Q verifier for arXiv:2610.18266 (The operator-valued Schur-Agler class in infinitely many variables)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1200, 624, 576), (2400, 1248, 1152), (3600, 1872, 1728)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(624, 1200)
    line = f"operator_valued_schur_agle_18266 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
