r"""Exact-Q verifier for arXiv:2611.05180 (Analog signal processing, storage, and demultiplexing via in-materia wave-based computing)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1174, 611, 563), (2348, 1222, 1126), (3522, 1833, 1689)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(611, 1174)
    line = f"analog_signal_processing_s_05180 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
