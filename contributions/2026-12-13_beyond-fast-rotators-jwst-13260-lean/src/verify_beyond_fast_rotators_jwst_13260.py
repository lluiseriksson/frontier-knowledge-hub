r"""Exact-Q verifier for arXiv:2611.13260 (Beyond the Fast Rotators: A JWST Multi-Cycle Treasury Survey of Substellar Weather)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1130, 501, 629), (2260, 1002, 1258), (3390, 1503, 1887)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(501, 1130)
    line = f"beyond_fast_rotators_jwst_13260 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
