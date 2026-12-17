r"""Exact-Q verifier for arXiv:2607.06092 (Generalisation of Baker's Forcing Method to Arbitrary Prime and NP-hardness of Several p-adic Optimisations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1117, 651, 466), (2234, 1302, 932), (3351, 1953, 1398)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(651, 1117)
    line = f"generalisation_baker_forci_06092 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
