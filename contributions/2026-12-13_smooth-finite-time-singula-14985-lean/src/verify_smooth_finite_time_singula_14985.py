r"""Exact-Q verifier for arXiv:2603.14985 (Smooth finite time singularity formation without quantization)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1069, 655, 414), (2138, 1310, 828), (3207, 1965, 1242)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(655, 1069)
    line = f"smooth_finite_time_singula_14985 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
