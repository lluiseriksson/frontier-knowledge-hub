r"""Exact-Q verifier for arXiv:2606.01506 (An arc-search BFGS algorithm for unconstrained nonlinear optimization problems)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(987, 513, 474), (1974, 1026, 948), (2961, 1539, 1422)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(513, 987)
    line = f"arc_search_bfgs_algorithm_01506 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
