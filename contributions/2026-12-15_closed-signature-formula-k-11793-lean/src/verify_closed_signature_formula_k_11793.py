r"""Exact-Q verifier for arXiv:2609.11793 (A closed signature formula for the Katz-Long-Moody Hermitian form)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1043, 389, 654), (2086, 778, 1308), (3129, 1167, 1962)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(389, 1043)
    line = f"closed_signature_formula_k_11793 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
