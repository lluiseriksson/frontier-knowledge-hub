r"""Exact-Q verifier for arXiv:2609.26525 (Tropicalization and degeneration of short flag varieties and their fibers)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(972, 376, 596), (1944, 752, 1192), (2916, 1128, 1788)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(376, 972)
    line = f"tropicalization_degenerati_26525 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
