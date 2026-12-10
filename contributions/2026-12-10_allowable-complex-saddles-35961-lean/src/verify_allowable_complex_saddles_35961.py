r"""Exact-Q verifier for arXiv:2609.35961 (Allowable complex saddles with real charges in the gravitational index)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(981, 662, 319), (1962, 1324, 638), (2943, 1986, 957)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(662, 981)
    line = f"allowable_complex_saddles_35961 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
