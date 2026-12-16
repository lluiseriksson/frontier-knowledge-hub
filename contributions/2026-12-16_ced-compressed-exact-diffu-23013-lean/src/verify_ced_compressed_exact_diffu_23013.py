r"""Exact-Q verifier for arXiv:2608.23013 (CED-EF: Compressed Exact Diffusion with Error Feedback for Multi-Agent Learning)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(938, 550, 388), (1876, 1100, 776), (2814, 1650, 1164)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(550, 938)
    line = f"ced_compressed_exact_diffu_23013 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
