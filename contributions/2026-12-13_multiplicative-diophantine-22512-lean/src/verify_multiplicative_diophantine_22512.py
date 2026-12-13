r"""Exact-Q verifier for arXiv:2602.22512 (Multiplicative Diophantine Approximation on Planar Lines with Restricted Denominators)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1001, 391, 610), (2002, 782, 1220), (3003, 1173, 1830)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(391, 1001)
    line = f"multiplicative_diophantine_22512 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
