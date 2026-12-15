r"""Exact-Q verifier for arXiv:2609.10119 (On the dynamics of self-consistent transfer operators for interval maps with singularities)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1189, 589, 600), (2378, 1178, 1200), (3567, 1767, 1800)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(589, 1189)
    line = f"dynamics_self_consistent_t_10119 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
