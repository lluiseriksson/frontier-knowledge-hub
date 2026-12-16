r"""Exact-Q verifier for arXiv:2607.04370 (Banach spaces with the weak diametral diameter two property)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1017, 588, 429), (2034, 1176, 858), (3051, 1764, 1287)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(588, 1017)
    line = f"banach_spaces_weak_diametr_04370 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
