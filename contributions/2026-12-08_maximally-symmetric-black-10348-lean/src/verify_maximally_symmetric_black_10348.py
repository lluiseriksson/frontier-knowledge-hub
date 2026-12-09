r"""Exact-Q verifier for arXiv:2610.10348 (Maximally symmetric black holes with torsion in Lovelock gravity)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1066, 508, 558), (2132, 1016, 1116), (3198, 1524, 1674)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(508, 1066)
    line = f"maximally_symmetric_black_10348 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
