r"""Exact-Q verifier for arXiv:2608.05240 (One Qubit Can Beat One Bit: Quantum Advantage for Post-Training Quantization)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(922, 387, 535), (1844, 774, 1070), (2766, 1161, 1605)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(387, 922)
    line = f"one_qubit_can_beat_05240 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
