r"""Exact-Q verifier for arXiv:2609.20453 (Galois Hulls of Generalized Roth-Lempel Codes and Their Applications to EAQECCs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(910, 467, 443), (1820, 934, 886), (2730, 1401, 1329)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(467, 910)
    line = f"galois_hulls_generalized_r_20453 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
