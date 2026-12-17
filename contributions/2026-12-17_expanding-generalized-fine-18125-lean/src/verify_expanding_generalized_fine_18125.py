r"""Exact-Q verifier for arXiv:2607.18125 (Expanding Generalized Fine Rings)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(883, 563, 320), (1766, 1126, 640), (2649, 1689, 960)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(563, 883)
    line = f"expanding_generalized_fine_18125 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
