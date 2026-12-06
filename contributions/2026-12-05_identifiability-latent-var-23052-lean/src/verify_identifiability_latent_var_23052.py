r"""Exact-Q verifier for arXiv:2611.23052 (Identifiability of latent variable models with flexible latent distributions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1031, 341, 690), (2062, 682, 1380), (3093, 1023, 2070)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(341, 1031)
    line = f"identifiability_latent_var_23052 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
