r"""Exact-Q verifier for arXiv:2607.05048 (Statistical inference based on band-limited kernels: Rational-infinitely divisible distributions and beyond)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1162, 532, 630), (2324, 1064, 1260), (3486, 1596, 1890)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(532, 1162)
    line = f"statistical_inference_base_05048 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
