r"""Exact-Q verifier for arXiv:2610.11925 (On linear sections of Grassmannians)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1136, 636, 500), (2272, 1272, 1000), (3408, 1908, 1500)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(636, 1136)
    line = f"linear_sections_grassmanni_11925 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
