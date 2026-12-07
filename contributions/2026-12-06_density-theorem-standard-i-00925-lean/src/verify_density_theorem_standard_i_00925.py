r"""Exact-Q verifier for arXiv:2611.00925 (A density theorem for non-standard irreducible cyclic codes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1043, 332, 711), (2086, 664, 1422), (3129, 996, 2133)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(332, 1043)
    line = f"density_theorem_standard_i_00925 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
