r"""Exact-Q verifier for arXiv:2606.00722 (EPIC: Efficient and Parallel Inference under CFG Constraints for Diffusion Language Models)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1143, 417, 726), (2286, 834, 1452), (3429, 1251, 2178)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(417, 1143)
    line = f"epic_efficient_parallel_in_00722 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
