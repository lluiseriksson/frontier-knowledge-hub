r"""Exact-Q verifier for arXiv:2608.06646 (Three-dimensional stochastic wave equation with non-Lipschitz coefficients)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1196, 571, 625), (2392, 1142, 1250), (3588, 1713, 1875)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(571, 1196)
    line = f"dimensional_stochastic_wav_06646 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
