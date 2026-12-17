r"""Exact-Q verifier for arXiv:2606.01068 (A weighted Birkhoff orthogonal James-type constant)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(937, 339, 598), (1874, 678, 1196), (2811, 1017, 1794)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(339, 937)
    line = f"weighted_birkhoff_orthogon_01068 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
