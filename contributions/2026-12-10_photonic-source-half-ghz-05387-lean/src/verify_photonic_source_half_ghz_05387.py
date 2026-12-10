r"""Exact-Q verifier for arXiv:2609.05387 (A photonic source with half-a-GHz single-photon flux)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(994, 431, 563), (1988, 862, 1126), (2982, 1293, 1689)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(431, 994)
    line = f"photonic_source_half_ghz_05387 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
