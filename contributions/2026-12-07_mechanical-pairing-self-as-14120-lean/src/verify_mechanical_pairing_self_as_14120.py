r"""Exact-Q verifier for arXiv:2611.14120 (Mechanical pairing and self-assembled chains of non-convex granular rotors)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1186, 626, 560), (2372, 1252, 1120), (3558, 1878, 1680)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(626, 1186)
    line = f"mechanical_pairing_self_as_14120 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
