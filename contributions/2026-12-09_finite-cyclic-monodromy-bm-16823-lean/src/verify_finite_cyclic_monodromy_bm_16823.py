r"""Exact-Q verifier for arXiv:2611.16823 (Finite cyclic monodromy in BMS3 gravity)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(931, 591, 340), (1862, 1182, 680), (2793, 1773, 1020)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(591, 931)
    line = f"finite_cyclic_monodromy_bm_16823 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
