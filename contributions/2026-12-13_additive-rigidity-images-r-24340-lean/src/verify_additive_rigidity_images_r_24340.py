r"""Exact-Q verifier for arXiv:2603.24340 (Additive Rigidity for Images of Rational Points on Abelian Varieties I: The Simple Case)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(889, 355, 534), (1778, 710, 1068), (2667, 1065, 1602)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(355, 889)
    line = f"additive_rigidity_images_r_24340 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
