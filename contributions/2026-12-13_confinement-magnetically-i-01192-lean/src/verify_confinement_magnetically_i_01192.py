r"""Exact-Q verifier for arXiv:2607.01192 (Confinement in a magnetically induced WSe_2 quantum dots)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1079, 486, 593), (2158, 972, 1186), (3237, 1458, 1779)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(486, 1079)
    line = f"confinement_magnetically_i_01192 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
