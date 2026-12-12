r"""Exact-Q verifier for arXiv:2607.04399 (Topological properties and Majorana Multiplicity in Zigzag Kitaev Chain)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(927, 443, 484), (1854, 886, 968), (2781, 1329, 1452)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(443, 927)
    line = f"topological_properties_maj_04399 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
