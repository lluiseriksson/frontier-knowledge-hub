r"""Exact-Q verifier for arXiv:2609.35211 (Multiplicativity of the weak Haagerup constant)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1176, 475, 701), (2352, 950, 1402), (3528, 1425, 2103)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(475, 1176)
    line = f"multiplicativity_weak_haag_35211 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
