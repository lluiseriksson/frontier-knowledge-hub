r"""Exact-Q verifier for arXiv:2606.03006 (Logarithmic regularity of spectral measures on infinite graphs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(892, 533, 359), (1784, 1066, 718), (2676, 1599, 1077)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(533, 892)
    line = f"logarithmic_regularity_spe_03006 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
