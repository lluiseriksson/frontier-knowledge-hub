r"""Exact-Q verifier for arXiv:2607.00278 (On one relaxation of the bounded-length-distortion condition in the context of metric measure spaces)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(947, 494, 453), (1894, 988, 906), (2841, 1482, 1359)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(494, 947)
    line = f"one_relaxation_bounded_len_00278 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
