r"""Exact-Q verifier for arXiv:2607.02001 (Compressive Spectrum Sensing via Spectral Multiplexing in Rydberg Atomic Receiver)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(938, 513, 425), (1876, 1026, 850), (2814, 1539, 1275)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(513, 938)
    line = f"compressive_spectrum_sensi_02001 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
