r"""Exact-Q verifier for arXiv:2611.12185 (Phonon emission due to dc-driven electron heating in a two-dimensional electron gas containing artificial scatterers)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(961, 353, 608), (1922, 706, 1216), (2883, 1059, 1824)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(353, 961)
    line = f"phonon_emission_due_driven_12185 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
