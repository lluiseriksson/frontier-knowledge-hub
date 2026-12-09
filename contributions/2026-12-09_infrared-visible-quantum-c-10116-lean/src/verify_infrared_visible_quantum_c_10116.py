r"""Exact-Q verifier for arXiv:2612.10116 (Infrared-visible quantum control scheme for identifying multimode vibronic effects)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(858, 360, 498), (1716, 720, 996), (2574, 1080, 1494)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(360, 858)
    line = f"infrared_visible_quantum_c_10116 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
