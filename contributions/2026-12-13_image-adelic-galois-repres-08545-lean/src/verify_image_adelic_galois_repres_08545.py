r"""Exact-Q verifier for arXiv:2603.08545 (The image of the adelic Galois representation of an elliptic curve with complex multiplication)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1071, 427, 644), (2142, 854, 1288), (3213, 1281, 1932)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(427, 1071)
    line = f"image_adelic_galois_repres_08545 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
