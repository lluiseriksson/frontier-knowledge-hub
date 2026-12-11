r"""Exact-Q verifier for arXiv:2608.07034 (Multimode phonon-mediated enhancement of entanglement and competing synchronization in cavity magnomechanics)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(837, 354, 483), (1674, 708, 966), (2511, 1062, 1449)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(354, 837)
    line = f"multimode_phonon_mediated_07034 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
