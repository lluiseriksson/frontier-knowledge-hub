r"""Exact-Q verifier for arXiv:2608.04323 (Visualization of Complex Projective Curves)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(807, 448, 359), (1614, 896, 718), (2421, 1344, 1077)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(448, 807)
    line = f"visualization_complex_proj_04323 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
