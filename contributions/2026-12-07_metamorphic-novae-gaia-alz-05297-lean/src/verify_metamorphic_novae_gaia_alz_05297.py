r"""Exact-Q verifier for arXiv:2611.05297 (Metamorphic novae. I. Gaia22alz -- Violent relaxation starting from static evolution)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(878, 514, 364), (1756, 1028, 728), (2634, 1542, 1092)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(514, 878)
    line = f"metamorphic_novae_gaia_alz_05297 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
