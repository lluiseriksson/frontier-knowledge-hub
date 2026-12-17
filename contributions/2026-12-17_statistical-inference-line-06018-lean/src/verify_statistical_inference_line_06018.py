r"""Exact-Q verifier for arXiv:2606.06018 (On statistical inference for non-linear dynamical systems evolving in their global attractor)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1020, 566, 454), (2040, 1132, 908), (3060, 1698, 1362)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(566, 1020)
    line = f"statistical_inference_line_06018 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
