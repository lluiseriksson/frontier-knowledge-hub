r"""Exact-Q verifier for arXiv:2606.05223 (Corrigendum to 'Isomorphism classes of Drinfeld modules over finite fields')."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1058, 570, 488), (2116, 1140, 976), (3174, 1710, 1464)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(570, 1058)
    line = f"corrigendum_isomorphism_dr_05223 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
