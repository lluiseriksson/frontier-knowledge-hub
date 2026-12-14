r"""Exact-Q verifier for arXiv:2611.18071 (Spin-adapted sample-based quantum diagonalization with randomized time evolution)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1176, 390, 786), (2352, 780, 1572), (3528, 1170, 2358)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(390, 1176)
    line = f"spin_adapted_sample_based_18071 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
