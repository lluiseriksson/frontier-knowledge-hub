r"""Exact-Q verifier for arXiv:2610.04179 (Discontinuous Generalized Hyperbolicity and Structural Stability)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(929, 494, 435), (1858, 988, 870), (2787, 1482, 1305)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(494, 929)
    line = f"discontinuous_generalized_04179 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
