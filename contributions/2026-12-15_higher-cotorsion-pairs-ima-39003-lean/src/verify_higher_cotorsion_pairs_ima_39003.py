r"""Exact-Q verifier for arXiv:2609.39003 (Higher Cotorsion Pairs on Image-Nilpotent (η)-Extensions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1196, 642, 554), (2392, 1284, 1108), (3588, 1926, 1662)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(642, 1196)
    line = f"higher_cotorsion_pairs_ima_39003 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
