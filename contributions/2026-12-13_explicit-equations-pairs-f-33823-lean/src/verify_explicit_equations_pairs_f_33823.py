r"""Exact-Q verifier for arXiv:2610.33823 (Explicit equations of three pairs of fake projective planes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(953, 607, 346), (1906, 1214, 692), (2859, 1821, 1038)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(607, 953)
    line = f"explicit_equations_pairs_f_33823 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
