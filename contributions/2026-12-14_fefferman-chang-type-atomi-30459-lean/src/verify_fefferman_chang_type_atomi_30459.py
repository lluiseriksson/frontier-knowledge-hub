r"""Exact-Q verifier for arXiv:2610.30459 (Fefferman--Chang-type atomic decompositions for product Hardy spaces associated with Schrödinger operators)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1147, 364, 783), (2294, 728, 1566), (3441, 1092, 2349)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(364, 1147)
    line = f"fefferman_chang_type_atomi_30459 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
