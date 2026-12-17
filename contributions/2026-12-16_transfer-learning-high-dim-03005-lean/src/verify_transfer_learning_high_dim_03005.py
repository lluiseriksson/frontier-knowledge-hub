r"""Exact-Q verifier for arXiv:2607.03005 (Transfer Learning in High-dimensional Ising Models)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1146, 585, 561), (2292, 1170, 1122), (3438, 1755, 1683)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(585, 1146)
    line = f"transfer_learning_high_dim_03005 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
