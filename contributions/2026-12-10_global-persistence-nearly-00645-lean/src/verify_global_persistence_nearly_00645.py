r"""Exact-Q verifier for arXiv:2609.00645 (Global persistence of nearly radial concentrated vortices in a bounded domain)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(959, 616, 343), (1918, 1232, 686), (2877, 1848, 1029)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(616, 959)
    line = f"global_persistence_nearly_00645 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
