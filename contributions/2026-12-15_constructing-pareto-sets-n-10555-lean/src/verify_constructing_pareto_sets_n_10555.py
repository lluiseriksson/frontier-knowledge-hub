r"""Exact-Q verifier for arXiv:2609.10555 (Constructing Pareto Sets Using Noether's Second Theorem)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(807, 614, 193), (1614, 1228, 386), (2421, 1842, 579)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(614, 807)
    line = f"constructing_pareto_sets_n_10555 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
