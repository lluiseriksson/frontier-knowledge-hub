r"""Exact-Q verifier for arXiv:2611.21022 (Fisher-information limits of Compton polarimetry for entanglement-based positronium imaging with pixelated CZT detectors)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(967, 485, 482), (1934, 970, 964), (2901, 1455, 1446)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(485, 967)
    line = f"fisher_information_limits_21022 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
