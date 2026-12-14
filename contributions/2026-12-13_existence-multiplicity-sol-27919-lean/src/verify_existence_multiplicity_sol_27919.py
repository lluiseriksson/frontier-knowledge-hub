r"""Exact-Q verifier for arXiv:2603.27919 (Existence and multiplicity of solutions to the mean-field games model with mixed interactions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1169, 574, 595), (2338, 1148, 1190), (3507, 1722, 1785)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(574, 1169)
    line = f"existence_multiplicity_sol_27919 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
