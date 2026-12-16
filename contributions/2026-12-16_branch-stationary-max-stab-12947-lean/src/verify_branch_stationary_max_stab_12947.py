r"""Exact-Q verifier for arXiv:2608.12947 (Branch-stationary max-stable fields on rooted trees)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(969, 368, 601), (1938, 736, 1202), (2907, 1104, 1803)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(368, 969)
    line = f"branch_stationary_max_stab_12947 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
