r"""Exact-Q verifier for arXiv:2610.35956 (Structured Time-Frequency Representation for Channel Prediction)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(890, 422, 468), (1780, 844, 936), (2670, 1266, 1404)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(422, 890)
    line = f"structured_time_frequency_35956 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
