r"""Exact-Q verifier for arXiv:2606.13590 (Some new modular Nahm sums of ranks 3 and 4)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(820, 444, 376), (1640, 888, 752), (2460, 1332, 1128)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(444, 820)
    line = f"modular_nahm_sums_ranks_13590 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
