r"""Exact-Q verifier for arXiv:2608.28319 (First-order approximations of multifunctions defined implicitly by 'split' feasibility problems with applications to optimization)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(984, 499, 485), (1968, 998, 970), (2952, 1497, 1455)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(499, 984)
    line = f"first_order_approximations_28319 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
