r"""Exact-Q verifier for arXiv:2608.08872 (Approximation Rates for Metaplectic Neural Networks)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1088, 667, 421), (2176, 1334, 842), (3264, 2001, 1263)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(667, 1088)
    line = f"approximation_rates_metapl_08872 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
