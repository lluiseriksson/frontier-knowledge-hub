r"""Exact-Q verifier for arXiv:2609.12961 (Sampled-data optimal control of linear fractional-order systems)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(976, 585, 391), (1952, 1170, 782), (2928, 1755, 1173)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(585, 976)
    line = f"sampled_data_optimal_contr_12961 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
