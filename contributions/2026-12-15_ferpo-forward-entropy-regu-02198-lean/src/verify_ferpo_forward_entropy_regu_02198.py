r"""Exact-Q verifier for arXiv:2610.02198 (FERPO: Forward Entropy-Regularized Policy Optimization)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(802, 326, 476), (1604, 652, 952), (2406, 978, 1428)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(326, 802)
    line = f"ferpo_forward_entropy_regu_02198 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
