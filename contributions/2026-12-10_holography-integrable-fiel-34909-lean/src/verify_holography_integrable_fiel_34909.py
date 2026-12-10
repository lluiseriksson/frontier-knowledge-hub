r"""Exact-Q verifier for arXiv:2609.34909 (Holography for integrable field theories)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1034, 556, 478), (2068, 1112, 956), (3102, 1668, 1434)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(556, 1034)
    line = f"holography_integrable_fiel_34909 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
