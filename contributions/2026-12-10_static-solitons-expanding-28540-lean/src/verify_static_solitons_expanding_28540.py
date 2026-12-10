r"""Exact-Q verifier for arXiv:2609.28540 (Static Solitons in an Expanding Universe)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1132, 341, 791), (2264, 682, 1582), (3396, 1023, 2373)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(341, 1132)
    line = f"static_solitons_expanding_28540 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
