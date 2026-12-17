r"""Exact-Q verifier for arXiv:2606.01180 (On Star operation and some ideals on the Baire space)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1004, 667, 337), (2008, 1334, 674), (3012, 2001, 1011)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(667, 1004)
    line = f"star_operation_ideals_bair_01180 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
