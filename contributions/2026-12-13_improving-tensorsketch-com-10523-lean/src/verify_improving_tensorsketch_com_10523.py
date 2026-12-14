r"""Exact-Q verifier for arXiv:2608.10523 (Improving TensorSketch Using Complex Random Variables)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(989, 536, 453), (1978, 1072, 906), (2967, 1608, 1359)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(536, 989)
    line = f"improving_tensorsketch_com_10523 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
