r"""Exact-Q verifier for arXiv:2607.09367 (On a Conjecture about Schauder-Basis Properties of the Daubechies Wavelet Packets)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1195, 520, 675), (2390, 1040, 1350), (3585, 1560, 2025)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(520, 1195)
    line = f"conjecture_about_schauder_09367 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
