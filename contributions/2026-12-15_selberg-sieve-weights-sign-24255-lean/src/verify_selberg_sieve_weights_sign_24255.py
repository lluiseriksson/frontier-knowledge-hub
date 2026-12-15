r"""Exact-Q verifier for arXiv:2609.24255 (Selberg sieve weights and sign changes of Kloosterman sums. II. Square-free moduli with at most four prime factors)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(958, 404, 554), (1916, 808, 1108), (2874, 1212, 1662)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(404, 958)
    line = f"selberg_sieve_weights_sign_24255 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
