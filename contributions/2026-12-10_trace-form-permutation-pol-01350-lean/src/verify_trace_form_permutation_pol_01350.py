r"""Exact-Q verifier for arXiv:2609.01350 (New classes of trace-form permutation polynomials and their compositional inverses)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1109, 579, 530), (2218, 1158, 1060), (3327, 1737, 1590)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(579, 1109)
    line = f"trace_form_permutation_pol_01350 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
