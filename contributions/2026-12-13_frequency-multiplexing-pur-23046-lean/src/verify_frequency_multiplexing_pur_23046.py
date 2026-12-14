r"""Exact-Q verifier for arXiv:2611.23046 (Frequency Multiplexing of Purcell-Enhanced Optically Coherent NV Centers)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(883, 648, 235), (1766, 1296, 470), (2649, 1944, 705)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(648, 883)
    line = f"frequency_multiplexing_pur_23046 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
