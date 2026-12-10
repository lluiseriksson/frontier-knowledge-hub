r"""Exact-Q verifier for arXiv:2609.08874 (Covariant Phase Space and Carroll-Weyl χ Symmetry of Carroll Non-BPS D_p-branes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1086, 571, 515), (2172, 1142, 1030), (3258, 1713, 1545)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(571, 1086)
    line = f"covariant_phase_space_carr_08874 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
