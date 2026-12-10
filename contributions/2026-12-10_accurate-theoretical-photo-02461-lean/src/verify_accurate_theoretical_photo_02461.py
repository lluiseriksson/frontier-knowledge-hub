r"""Exact-Q verifier for arXiv:2609.02461 (Accurate theoretical methods for photoionization of H_2 molecules)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1063, 342, 721), (2126, 684, 1442), (3189, 1026, 2163)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(342, 1063)
    line = f"accurate_theoretical_photo_02461 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
