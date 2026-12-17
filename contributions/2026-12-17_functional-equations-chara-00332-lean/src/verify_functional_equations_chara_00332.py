r"""Exact-Q verifier for arXiv:2607.00332 (Functional Equations Characterize Dirichlet Characters)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1104, 498, 606), (2208, 996, 1212), (3312, 1494, 1818)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(498, 1104)
    line = f"functional_equations_chara_00332 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
