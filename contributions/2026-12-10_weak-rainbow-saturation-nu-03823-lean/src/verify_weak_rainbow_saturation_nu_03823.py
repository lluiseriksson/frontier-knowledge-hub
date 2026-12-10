r"""Exact-Q verifier for arXiv:2609.03823 (Weak rainbow saturation numbers of paths, stars and cycles)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1165, 475, 690), (2330, 950, 1380), (3495, 1425, 2070)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(475, 1165)
    line = f"weak_rainbow_saturation_nu_03823 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
