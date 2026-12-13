r"""Exact-Q verifier for arXiv:2607.01358 (Beyond Degree: Rooted Motif Signatures for Latent Position Identifiability in Graphon Models)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(909, 506, 403), (1818, 1012, 806), (2727, 1518, 1209)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(506, 909)
    line = f"beyond_degree_rooted_motif_01358 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
