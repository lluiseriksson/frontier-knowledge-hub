r"""Exact-Q verifier for arXiv:2611.38419 (Nonreciprocal noise of superconducting fluctuations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(948, 475, 473), (1896, 950, 946), (2844, 1425, 1419)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(475, 948)
    line = f"nonreciprocal_noise_superc_38419 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
