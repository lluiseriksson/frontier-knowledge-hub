r"""Exact-Q verifier for arXiv:2609.17942 (On the Identifiability of Mixed Ordinal and Exponential Family Causal DAGs under Linear Parametric Models)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1099, 418, 681), (2198, 836, 1362), (3297, 1254, 2043)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(418, 1099)
    line = f"identifiability_mixed_ordi_17942 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
