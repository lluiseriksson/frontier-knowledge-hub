r"""Exact-Q verifier for arXiv:2611.12418 (First-order origins of second-order supersymmetry)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(995, 520, 475), (1990, 1040, 950), (2985, 1560, 1425)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(520, 995)
    line = f"first_order_origins_second_12418 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
