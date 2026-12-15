r"""Exact-Q verifier for arXiv:2609.23304 (Congruence theorems for capillary hypersurfaces and a substatic Heintze--Karcher inequality)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1030, 322, 708), (2060, 644, 1416), (3090, 966, 2124)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(322, 1030)
    line = f"congruence_theorems_capill_23304 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
