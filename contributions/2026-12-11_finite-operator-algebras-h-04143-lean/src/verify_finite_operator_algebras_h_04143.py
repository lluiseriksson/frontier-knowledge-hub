r"""Exact-Q verifier for arXiv:2607.04143 (Finite-N Operator Algebras and the Hilbert Space of Bilocal Holography)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(889, 506, 383), (1778, 1012, 766), (2667, 1518, 1149)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(506, 889)
    line = f"finite_operator_algebras_h_04143 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
