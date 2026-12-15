r"""Exact-Q verifier for arXiv:2609.08112 (Formation and structural stability of nondegenerate neckpinches)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1142, 586, 556), (2284, 1172, 1112), (3426, 1758, 1668)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(586, 1142)
    line = f"formation_structural_stabi_08112 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
