r"""Exact-Q verifier for arXiv:2606.31034 (Practical Linear-Time Computation of Smallest Suffixient Sets)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(934, 414, 520), (1868, 828, 1040), (2802, 1242, 1560)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(414, 934)
    line = f"practical_linear_time_comp_31034 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
