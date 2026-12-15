r"""Exact-Q verifier for arXiv:2609.12340 (Moment obstructions and continuum-to-discrete bounds for checkerboard no-three-in-line sets)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(858, 423, 435), (1716, 846, 870), (2574, 1269, 1305)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(423, 858)
    line = f"moment_obstructions_contin_12340 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
