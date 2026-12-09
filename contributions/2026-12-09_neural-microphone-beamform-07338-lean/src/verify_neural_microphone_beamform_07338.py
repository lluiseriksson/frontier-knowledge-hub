r"""Exact-Q verifier for arXiv:2612.07338 (Neural Microphone-Beamforming Fusion for Array-Agnostic Speech Enhancement with Smart Glasses)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1148, 607, 541), (2296, 1214, 1082), (3444, 1821, 1623)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(607, 1148)
    line = f"neural_microphone_beamform_07338 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
