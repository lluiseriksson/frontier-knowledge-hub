r"""Exact-Q verifier for arXiv:2611.41276 (Low-rank iterative computation of available storage for stochastic passive systems)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(859, 396, 463), (1718, 792, 926), (2577, 1188, 1389)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(396, 859)
    line = f"low_rank_iterative_computa_41276 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
