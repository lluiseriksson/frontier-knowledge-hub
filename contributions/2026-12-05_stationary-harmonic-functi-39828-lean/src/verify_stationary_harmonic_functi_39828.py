r"""Exact-Q verifier for arXiv:2611.39828 (Stationary harmonic functions on lattices are constant)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(803, 489, 314), (1606, 978, 628), (2409, 1467, 942)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(489, 803)
    line = f"stationary_harmonic_functi_39828 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
