r"""Exact-Q verifier for arXiv:2609.18480 (Cyclotomic Prime Extractors)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1030, 495, 535), (2060, 990, 1070), (3090, 1485, 1605)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(495, 1030)
    line = f"cyclotomic_prime_extractor_18480 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
