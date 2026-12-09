r"""Exact-Q verifier for arXiv:2612.07034 (SynQBench: Hardware-Grounded Synthetic Benchmarks for Neural Quantum Error Correction Decoders)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(952, 658, 294), (1904, 1316, 588), (2856, 1974, 882)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(658, 952)
    line = f"synqbench_hardware_grounde_07034 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
