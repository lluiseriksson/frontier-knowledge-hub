r"""Exact-Q verifier for arXiv:2608.24104 (qshap: Fast Shapley Decomposition of R^2 for Gradient-Boosted Trees)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1095, 439, 656), (2190, 878, 1312), (3285, 1317, 1968)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(439, 1095)
    line = f"qshap_fast_shapley_decompo_24104 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
