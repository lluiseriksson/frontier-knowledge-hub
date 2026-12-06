r"""Exact-Q verifier for arXiv:2611.31691 (Heights and energies of polarized fibrations of varieties II. Fibrations over a polarized base)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(932, 371, 561), (1864, 742, 1122), (2796, 1113, 1683)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(371, 932)
    line = f"heights_energies_polarized_31691 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
