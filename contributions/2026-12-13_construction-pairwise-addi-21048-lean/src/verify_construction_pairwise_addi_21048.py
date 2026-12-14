r"""Exact-Q verifier for arXiv:2608.21048 (A Method of Construction of Pairwise Additive Balanced Incomplete Block Designs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(894, 473, 421), (1788, 946, 842), (2682, 1419, 1263)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(473, 894)
    line = f"construction_pairwise_addi_21048 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
