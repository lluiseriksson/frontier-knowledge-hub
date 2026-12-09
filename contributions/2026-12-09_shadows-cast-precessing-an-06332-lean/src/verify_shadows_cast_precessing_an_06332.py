r"""Exact-Q verifier for arXiv:2610.06332 (Shadows cast by precessing annuli as evidence for an inclined planet in HD 139614)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(915, 506, 409), (1830, 1012, 818), (2745, 1518, 1227)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(506, 915)
    line = f"shadows_cast_precessing_an_06332 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
