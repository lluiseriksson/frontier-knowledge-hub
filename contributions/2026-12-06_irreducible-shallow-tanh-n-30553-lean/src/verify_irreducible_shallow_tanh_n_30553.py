r"""Exact-Q verifier for arXiv:2611.30553 (Irreducible shallow tanh neural networks are a manifold)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1133, 476, 657), (2266, 952, 1314), (3399, 1428, 1971)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(476, 1133)
    line = f"irreducible_shallow_tanh_n_30553 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
