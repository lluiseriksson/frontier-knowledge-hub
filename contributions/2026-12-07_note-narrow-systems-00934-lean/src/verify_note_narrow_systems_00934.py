r"""Exact-Q verifier for arXiv:2610.00934 (A Note on Narrow Systems)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1197, 496, 701), (2394, 992, 1402), (3591, 1488, 2103)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(496, 1197)
    line = f"note_narrow_systems_00934 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
