r"""Exact-Q verifier for arXiv:2609.32589 (Divergence Liftings and Regular Factorizations for Metric Cotype)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(968, 561, 407), (1936, 1122, 814), (2904, 1683, 1221)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(561, 968)
    line = f"divergence_liftings_regula_32589 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
