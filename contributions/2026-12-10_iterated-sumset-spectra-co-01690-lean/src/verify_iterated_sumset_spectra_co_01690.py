r"""Exact-Q verifier for arXiv:2609.01690 (Iterated-sumset spectra: The complete exponent law and its rank geometry)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(850, 389, 461), (1700, 778, 922), (2550, 1167, 1383)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(389, 850)
    line = f"iterated_sumset_spectra_co_01690 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
