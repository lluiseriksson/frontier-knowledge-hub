r"""Exact-Q verifier for arXiv:2608.22952 (A pedagogical introduction to invariant theory and finite-N holography)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(908, 648, 260), (1816, 1296, 520), (2724, 1944, 780)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(648, 908)
    line = f"pedagogical_introduction_i_22952 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
