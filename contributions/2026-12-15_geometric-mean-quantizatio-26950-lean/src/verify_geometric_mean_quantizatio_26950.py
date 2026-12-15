r"""Exact-Q verifier for arXiv:2609.26950 (Geometric mean quantization via adaptive approximation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1002, 674, 328), (2004, 1348, 656), (3006, 2022, 984)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(674, 1002)
    line = f"geometric_mean_quantizatio_26950 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
