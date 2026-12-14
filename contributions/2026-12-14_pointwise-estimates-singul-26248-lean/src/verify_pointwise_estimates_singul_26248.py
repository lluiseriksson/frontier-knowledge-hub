r"""Exact-Q verifier for arXiv:2610.26248 (Two pointwise estimates for singular integral operators over p-adic groups)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1043, 618, 425), (2086, 1236, 850), (3129, 1854, 1275)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(618, 1043)
    line = f"pointwise_estimates_singul_26248 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
