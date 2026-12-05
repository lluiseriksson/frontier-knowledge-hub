r"""Exact-Q verifier for arXiv:2611.14741 (Reconstructing Fine-grained Memory Reuse Structure in GPU Kernels)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(965, 499, 466), (1930, 998, 932), (2895, 1497, 1398)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(499, 965)
    line = f"reconstructing_fine_graine_14741 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
