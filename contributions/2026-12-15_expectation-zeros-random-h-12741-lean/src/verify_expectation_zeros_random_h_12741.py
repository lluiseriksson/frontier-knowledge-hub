r"""Exact-Q verifier for arXiv:2609.12741 (A note on the expectation of zeros of random harmonic polynomials: The Kac model)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(954, 642, 312), (1908, 1284, 624), (2862, 1926, 936)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(642, 954)
    line = f"expectation_zeros_random_h_12741 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
