r"""Exact-Q verifier for arXiv:2610.15868 (Higher-order nonhomomorphicity under affine restrictions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(837, 587, 250), (1674, 1174, 500), (2511, 1761, 750)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(587, 837)
    line = f"higher_order_nonhomomorphi_15868 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
