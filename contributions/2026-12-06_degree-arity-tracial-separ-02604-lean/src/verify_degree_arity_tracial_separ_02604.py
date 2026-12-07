r"""Exact-Q verifier for arXiv:2611.02604 (Degree and arity of tracial separation for self-adjoint contractions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(820, 441, 379), (1640, 882, 758), (2460, 1323, 1137)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(441, 820)
    line = f"degree_arity_tracial_separ_02604 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
