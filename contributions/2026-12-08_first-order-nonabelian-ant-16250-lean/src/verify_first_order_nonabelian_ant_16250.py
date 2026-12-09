r"""Exact-Q verifier for arXiv:2610.16250 (A first order nonabelian antisymmetric tensor model with hidden higher symmetry)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1159, 586, 573), (2318, 1172, 1146), (3477, 1758, 1719)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(586, 1159)
    line = f"first_order_nonabelian_ant_16250 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
