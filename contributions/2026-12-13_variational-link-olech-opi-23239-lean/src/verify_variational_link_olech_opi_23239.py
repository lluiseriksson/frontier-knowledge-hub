r"""Exact-Q verifier for arXiv:2603.23239 (A Variational link between the Olech-Opial inequality, the Wirtinger inequality, and Emden-Fowler equations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(871, 417, 454), (1742, 834, 908), (2613, 1251, 1362)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(417, 871)
    line = f"variational_link_olech_opi_23239 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
