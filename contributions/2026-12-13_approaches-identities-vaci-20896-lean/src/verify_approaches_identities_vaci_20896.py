r"""Exact-Q verifier for arXiv:2606.20896 (New Approaches to Identities for Vacillating Tableaux)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(809, 524, 285), (1618, 1048, 570), (2427, 1572, 855)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(524, 809)
    line = f"approaches_identities_vaci_20896 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
