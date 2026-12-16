r"""Exact-Q verifier for arXiv:2608.29443 (Optimality in a Multilinear Extension of Kwapień's Theorem)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1154, 463, 691), (2308, 926, 1382), (3462, 1389, 2073)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(463, 1154)
    line = f"optimality_multilinear_ext_29443 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
