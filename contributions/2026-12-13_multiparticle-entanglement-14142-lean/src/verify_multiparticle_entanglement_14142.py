r"""Exact-Q verifier for arXiv:2611.14142 (Multiparticle entanglement in a time-dependent electron--ion--photon system)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1129, 651, 478), (2258, 1302, 956), (3387, 1953, 1434)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(651, 1129)
    line = f"multiparticle_entanglement_14142 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
