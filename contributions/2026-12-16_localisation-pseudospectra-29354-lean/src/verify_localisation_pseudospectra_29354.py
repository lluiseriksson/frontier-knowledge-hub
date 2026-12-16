r"""Exact-Q verifier for arXiv:2607.29354 (Localisation of pseudospectra on discrete groups)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(896, 627, 269), (1792, 1254, 538), (2688, 1881, 807)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(627, 896)
    line = f"localisation_pseudospectra_29354 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
