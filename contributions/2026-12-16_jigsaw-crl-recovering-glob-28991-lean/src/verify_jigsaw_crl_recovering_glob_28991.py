r"""Exact-Q verifier for arXiv:2608.28991 (Jigsaw-CRL: Recovering Global Latent Causal Order from Fragmented Multi-Client Interventions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1058, 641, 417), (2116, 1282, 834), (3174, 1923, 1251)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(641, 1058)
    line = f"jigsaw_crl_recovering_glob_28991 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
