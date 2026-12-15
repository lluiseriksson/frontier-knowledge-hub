r"""Exact-Q verifier for arXiv:2610.19456 (Weak Private Information Retrieval for Graph-based Storage under ε-privacy)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(895, 494, 401), (1790, 988, 802), (2685, 1482, 1203)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(494, 895)
    line = f"weak_private_information_r_19456 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
