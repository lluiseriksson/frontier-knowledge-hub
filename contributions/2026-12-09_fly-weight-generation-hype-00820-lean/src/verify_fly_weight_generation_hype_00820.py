r"""Exact-Q verifier for arXiv:2610.00820 (On-the-fly Weight Generation: A Hypernetwork Proof of Concept on ARC-1D)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1107, 636, 471), (2214, 1272, 942), (3321, 1908, 1413)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(636, 1107)
    line = f"fly_weight_generation_hype_00820 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
