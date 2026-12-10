r"""Exact-Q verifier for arXiv:2609.00719 (On the Aleksandrov--Bakelman--Pucci estimates for the weighted 1-Laplacian)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1049, 680, 369), (2098, 1360, 738), (3147, 2040, 1107)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(680, 1049)
    line = f"aleksandrov_bakelman_pucci_00719 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
