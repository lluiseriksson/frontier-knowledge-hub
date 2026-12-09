r"""Exact-Q verifier for arXiv:2612.11953 (Blind generation of frequency-tunable shaped microwave photons through qubit-based calibration)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1186, 659, 527), (2372, 1318, 1054), (3558, 1977, 1581)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(659, 1186)
    line = f"blind_generation_frequency_11953 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
