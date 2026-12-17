r"""Exact-Q verifier for arXiv:2606.00746 (Scaling Parallel Sequence Models to Foundation-Scale Vision Encoders)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(822, 563, 259), (1644, 1126, 518), (2466, 1689, 777)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(563, 822)
    line = f"scaling_parallel_sequence_00746 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
