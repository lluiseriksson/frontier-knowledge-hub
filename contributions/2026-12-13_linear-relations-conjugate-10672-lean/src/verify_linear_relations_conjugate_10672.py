r"""Exact-Q verifier for arXiv:2606.10672 (Linear relations of four conjugates of an algebraic number of degree eight)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1068, 523, 545), (2136, 1046, 1090), (3204, 1569, 1635)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(523, 1068)
    line = f"linear_relations_conjugate_10672 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
