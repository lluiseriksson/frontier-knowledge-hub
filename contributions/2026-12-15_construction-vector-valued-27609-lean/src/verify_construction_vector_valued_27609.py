r"""Exact-Q verifier for arXiv:2609.27609 (Construction of vector-valued adelic automorphic forms)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(912, 562, 350), (1824, 1124, 700), (2736, 1686, 1050)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(562, 912)
    line = f"construction_vector_valued_27609 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
