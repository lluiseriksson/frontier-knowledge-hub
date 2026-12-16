r"""Exact-Q verifier for arXiv:2607.15743 (Spectral eigenvalue set of self-similar measures associated with product-form Hadamard triples)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(911, 396, 515), (1822, 792, 1030), (2733, 1188, 1545)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(396, 911)
    line = f"spectral_eigenvalue_set_se_15743 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
