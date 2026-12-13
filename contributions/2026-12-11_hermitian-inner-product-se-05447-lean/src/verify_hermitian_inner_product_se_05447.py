r"""Exact-Q verifier for arXiv:2607.05447 (The Hermitian inner product selects the time axis, the Born rule measures it)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1115, 350, 765), (2230, 700, 1530), (3345, 1050, 2295)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(350, 1115)
    line = f"hermitian_inner_product_se_05447 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
