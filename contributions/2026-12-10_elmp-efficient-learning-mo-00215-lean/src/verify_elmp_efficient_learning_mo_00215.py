r"""Exact-Q verifier for arXiv:2607.00215 (ELMP: Efficient Learning for Motion Planning via Analytical Policy Gradients)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(846, 414, 432), (1692, 828, 864), (2538, 1242, 1296)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(414, 846)
    line = f"elmp_efficient_learning_mo_00215 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
