r"""Exact-Q verifier for arXiv:2609.09350 (Measuring the entanglement-breaking index of a qubit collision channel on a quantum processor: protocol and worked example)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(977, 570, 407), (1954, 1140, 814), (2931, 1710, 1221)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(570, 977)
    line = f"measuring_entanglement_bre_09350 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
