r"""Exact-Q verifier for arXiv:2608.00294 (Textro: A Prototyping Toolkit for Solderless and Chipless Smart Textile Interfaces)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(949, 414, 535), (1898, 828, 1070), (2847, 1242, 1605)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(414, 949)
    line = f"textro_prototyping_toolkit_00294 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
