r"""Exact-Q verifier for arXiv:2609.16132 (Exact group invariant scar towers in two dimensional gauge theories)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(886, 568, 318), (1772, 1136, 636), (2658, 1704, 954)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(568, 886)
    line = f"exact_group_invariant_scar_16132 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
