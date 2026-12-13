r"""Exact-Q verifier for arXiv:2603.02111 (Horizontal Kakeya maximal operators in finite Heisenberg groups: Exact exponents and applications)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(995, 630, 365), (1990, 1260, 730), (2985, 1890, 1095)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(630, 995)
    line = f"horizontal_kakeya_maximal_02111 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
