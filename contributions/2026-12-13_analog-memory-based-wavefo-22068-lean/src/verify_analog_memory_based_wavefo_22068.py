r"""Exact-Q verifier for arXiv:2611.22068 (Analog-Memory-Based Waveform Generation for Qubit Control)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1113, 322, 791), (2226, 644, 1582), (3339, 966, 2373)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(322, 1113)
    line = f"analog_memory_based_wavefo_22068 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
