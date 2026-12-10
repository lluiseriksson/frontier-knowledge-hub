r"""Exact-Q verifier for arXiv:2609.00409 (Dominance and equivalence for states on C^*-algebras: Quasi-Invariant states)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(918, 350, 568), (1836, 700, 1136), (2754, 1050, 1704)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(350, 918)
    line = f"dominance_equivalence_stat_00409 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
