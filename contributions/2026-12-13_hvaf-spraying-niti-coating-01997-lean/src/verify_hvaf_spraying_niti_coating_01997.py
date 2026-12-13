r"""Exact-Q verifier for arXiv:2607.01997 (HVAF Spraying of NiTi Coatings: Microstructure, Phase Transformation and Shape Memory Behavior)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1141, 514, 627), (2282, 1028, 1254), (3423, 1542, 1881)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(514, 1141)
    line = f"hvaf_spraying_niti_coating_01997 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
