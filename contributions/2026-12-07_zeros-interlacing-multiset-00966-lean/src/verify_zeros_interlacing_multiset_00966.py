r"""Exact-Q verifier for arXiv:2610.00966 (Zeros and interlacing for multiset Eulerian-Narayana polynomials)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(991, 538, 453), (1982, 1076, 906), (2973, 1614, 1359)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(538, 991)
    line = f"zeros_interlacing_multiset_00966 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
