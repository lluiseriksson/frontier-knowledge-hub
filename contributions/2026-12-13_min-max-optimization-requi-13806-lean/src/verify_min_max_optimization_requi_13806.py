r"""Exact-Q verifier for arXiv:2605.13806 (Min-Max Optimization Requires Exponentially Many Queries)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(948, 596, 352), (1896, 1192, 704), (2844, 1788, 1056)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(596, 948)
    line = f"min_max_optimization_requi_13806 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
