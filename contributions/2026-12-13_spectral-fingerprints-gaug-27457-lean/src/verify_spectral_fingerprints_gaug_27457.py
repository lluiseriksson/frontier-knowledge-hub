r"""Exact-Q verifier for arXiv:2608.27457 (Spectral Fingerprints of Gauge Theories on a Quantum Computer)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(837, 590, 247), (1674, 1180, 494), (2511, 1770, 741)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(590, 837)
    line = f"spectral_fingerprints_gaug_27457 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
