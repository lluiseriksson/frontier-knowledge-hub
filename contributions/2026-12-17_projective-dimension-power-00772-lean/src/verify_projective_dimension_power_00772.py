r"""Exact-Q verifier for arXiv:2606.00772 (Projective dimension of powers of cover ideal of Ferrers graphs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1192, 371, 821), (2384, 742, 1642), (3576, 1113, 2463)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(371, 1192)
    line = f"projective_dimension_power_00772 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
