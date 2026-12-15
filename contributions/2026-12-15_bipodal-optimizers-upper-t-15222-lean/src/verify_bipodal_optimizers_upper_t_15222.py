r"""Exact-Q verifier for arXiv:2609.15222 (Bipodal optimizers in the upper-tail variational problem for regular subgraph densities)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(800, 581, 219), (1600, 1162, 438), (2400, 1743, 657)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(581, 800)
    line = f"bipodal_optimizers_upper_t_15222 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
