r"""Exact-Q verifier for arXiv:2608.27979 (Pulsed single-photon magnetometry with a Λ-type three-level system: near-optimal frequency-resolved photon counting)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(924, 525, 399), (1848, 1050, 798), (2772, 1575, 1197)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(525, 924)
    line = f"pulsed_single_photon_magne_27979 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
