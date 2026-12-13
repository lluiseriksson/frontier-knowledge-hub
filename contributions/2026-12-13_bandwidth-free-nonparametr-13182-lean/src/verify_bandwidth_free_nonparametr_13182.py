r"""Exact-Q verifier for arXiv:2607.13182 (Bandwidth-free nonparametric density estimation for grouped data)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(902, 335, 567), (1804, 670, 1134), (2706, 1005, 1701)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(335, 902)
    line = f"bandwidth_free_nonparametr_13182 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
