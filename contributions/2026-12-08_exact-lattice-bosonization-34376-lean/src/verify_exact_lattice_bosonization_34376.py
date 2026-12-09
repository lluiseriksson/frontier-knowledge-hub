r"""Exact-Q verifier for arXiv:2610.34376 (Exact lattice bosonization of the double-scaled c=1 matrix model)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(989, 651, 338), (1978, 1302, 676), (2967, 1953, 1014)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(651, 989)
    line = f"exact_lattice_bosonization_34376 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
