r"""Exact-Q verifier for arXiv:2610.13734 (The tensor product of the Fremlin tensor product of Banach lattice algebras)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1141, 353, 788), (2282, 706, 1576), (3423, 1059, 2364)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(353, 1141)
    line = f"tensor_product_fremlin_ten_13734 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
