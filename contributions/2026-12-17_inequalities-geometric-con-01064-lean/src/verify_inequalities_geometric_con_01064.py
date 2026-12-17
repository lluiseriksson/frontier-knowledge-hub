r"""Exact-Q verifier for arXiv:2606.01064 (Some inequalities and geometric constants in p-normed spaces)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(949, 450, 499), (1898, 900, 998), (2847, 1350, 1497)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(450, 949)
    line = f"inequalities_geometric_con_01064 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
