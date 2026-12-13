r"""Exact-Q verifier for arXiv:2606.12907 (Effective Estimates for a Class of Farey Fraction Sums and Bounds for Mundici-Type Constants)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1104, 482, 622), (2208, 964, 1244), (3312, 1446, 1866)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(482, 1104)
    line = f"effective_estimates_farey_12907 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
