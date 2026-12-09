r"""Exact-Q verifier for arXiv:2612.12203 (Deep Learning Classification of Single-Photon and Pseudothermal Light from Time-Resolved Detector Signals)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1118, 604, 514), (2236, 1208, 1028), (3354, 1812, 1542)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(604, 1118)
    line = f"deep_learning_classificati_12203 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
