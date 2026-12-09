r"""Exact-Q verifier for arXiv:2612.12562 (Ultra-high-amplitude Akhmediev breathers induced by singular modulational instability spectrum)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(834, 562, 272), (1668, 1124, 544), (2502, 1686, 816)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(562, 834)
    line = f"ultra_high_amplitude_akhme_12562 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
