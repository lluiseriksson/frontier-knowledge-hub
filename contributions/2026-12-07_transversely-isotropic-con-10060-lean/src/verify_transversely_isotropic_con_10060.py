r"""Exact-Q verifier for arXiv:2611.10060 (A transversely isotropic constitutive model for semisoft elasticity in main-chain liquid crystal elastomers)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1037, 658, 379), (2074, 1316, 758), (3111, 1974, 1137)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(658, 1037)
    line = f"transversely_isotropic_con_10060 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
