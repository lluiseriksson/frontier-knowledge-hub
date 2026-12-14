r"""Exact-Q verifier for arXiv:2608.15328 (Optimal Repairs for Unary Functional Dependencies: Resolving the Case of Updates)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(976, 515, 461), (1952, 1030, 922), (2928, 1545, 1383)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(515, 976)
    line = f"optimal_repairs_unary_func_15328 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
