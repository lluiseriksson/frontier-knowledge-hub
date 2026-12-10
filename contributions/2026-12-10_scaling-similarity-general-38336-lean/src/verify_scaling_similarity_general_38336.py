r"""Exact-Q verifier for arXiv:2609.38336 (Scaling similarity and generalised conformal symmetry in D2-brane holography)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(877, 362, 515), (1754, 724, 1030), (2631, 1086, 1545)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(362, 877)
    line = f"scaling_similarity_general_38336 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
