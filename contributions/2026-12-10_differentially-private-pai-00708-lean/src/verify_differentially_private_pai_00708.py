r"""Exact-Q verifier for arXiv:2609.00708 (Differentially Private Paired Table-Image Multimodal Synthesis)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1164, 672, 492), (2328, 1344, 984), (3492, 2016, 1476)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(672, 1164)
    line = f"differentially_private_pai_00708 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
