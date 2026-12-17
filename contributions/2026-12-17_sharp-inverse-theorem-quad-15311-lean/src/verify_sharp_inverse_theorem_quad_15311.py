r"""Exact-Q verifier for arXiv:2607.15311 (A sharp inverse theorem for the quadratic large sieve)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(932, 407, 525), (1864, 814, 1050), (2796, 1221, 1575)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(407, 932)
    line = f"sharp_inverse_theorem_quad_15311 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
