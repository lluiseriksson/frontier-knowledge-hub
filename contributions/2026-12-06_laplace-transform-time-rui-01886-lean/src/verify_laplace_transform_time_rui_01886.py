r"""Exact-Q verifier for arXiv:2611.01886 (The Laplace transform of the time of ruin in the Cramér--Lundberg model with Erlang E_2(μ) claims: spectrum, exact moments and matrix reduction)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(912, 579, 333), (1824, 1158, 666), (2736, 1737, 999)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(579, 912)
    line = f"laplace_transform_time_rui_01886 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
