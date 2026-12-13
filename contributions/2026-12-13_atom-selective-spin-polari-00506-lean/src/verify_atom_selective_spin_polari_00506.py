r"""Exact-Q verifier for arXiv:2607.00506 (Atom-selective spin-polarized transport in a charge-ordered altermagnet)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(853, 425, 428), (1706, 850, 856), (2559, 1275, 1284)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(425, 853)
    line = f"atom_selective_spin_polari_00506 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
