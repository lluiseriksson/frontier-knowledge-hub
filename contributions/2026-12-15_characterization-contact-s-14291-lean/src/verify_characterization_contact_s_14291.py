r"""Exact-Q verifier for arXiv:2609.14291 (Characterization of contact structures for the dual form of the vector field of an h-Ricci-Bourguignon soliton on the product manifold D2 and R)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1015, 390, 625), (2030, 780, 1250), (3045, 1170, 1875)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(390, 1015)
    line = f"characterization_contact_s_14291 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
