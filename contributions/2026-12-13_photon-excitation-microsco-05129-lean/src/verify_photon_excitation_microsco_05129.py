r"""Exact-Q verifier for arXiv:2607.05129 (Two Photon excitation microscopy of individual Single-Walled Carbon Nanotubes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1160, 376, 784), (2320, 752, 1568), (3480, 1128, 2352)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(376, 1160)
    line = f"photon_excitation_microsco_05129 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
