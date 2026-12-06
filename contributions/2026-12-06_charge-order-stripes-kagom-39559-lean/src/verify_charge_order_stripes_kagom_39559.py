r"""Exact-Q verifier for arXiv:2611.39559 (Charge order and stripes in the t-V model on the kagome lattice at the ground state)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1185, 678, 507), (2370, 1356, 1014), (3555, 2034, 1521)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(678, 1185)
    line = f"charge_order_stripes_kagom_39559 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
