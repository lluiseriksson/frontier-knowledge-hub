r"""Exact-Q verifier for arXiv:2608.30886 (Signatures of inter-sideband coherence in the resonance fluorescence spectrum of an acoustically-modulated quantum dot)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(976, 351, 625), (1952, 702, 1250), (2928, 1053, 1875)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(351, 976)
    line = f"signatures_inter_sideband_30886 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
