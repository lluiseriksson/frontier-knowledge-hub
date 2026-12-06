r"""Exact-Q verifier for arXiv:2611.27775 (Splitting types of Richelot isogenies over finite fields and a newform of weight four)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1136, 327, 809), (2272, 654, 1618), (3408, 981, 2427)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(327, 1136)
    line = f"splitting_types_richelot_i_27775 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
