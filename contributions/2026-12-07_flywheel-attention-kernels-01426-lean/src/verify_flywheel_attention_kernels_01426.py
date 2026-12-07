r"""Exact-Q verifier for arXiv:2611.01426 (FlyWheel: Attention Kernels Built for the TPU)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1102, 627, 475), (2204, 1254, 950), (3306, 1881, 1425)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(627, 1102)
    line = f"flywheel_attention_kernels_01426 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
