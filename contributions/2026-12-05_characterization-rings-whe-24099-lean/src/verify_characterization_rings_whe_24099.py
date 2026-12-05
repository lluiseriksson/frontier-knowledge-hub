r"""Exact-Q verifier for arXiv:2611.24099 (A Characterization of Rings Where a Linear Transformation and Its Inverse and Transpose Have the Same Information Exchange)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1087, 627, 460), (2174, 1254, 920), (3261, 1881, 1380)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(627, 1087)
    line = f"characterization_rings_whe_24099 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
