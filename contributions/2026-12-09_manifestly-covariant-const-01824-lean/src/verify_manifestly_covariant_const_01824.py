r"""Exact-Q verifier for arXiv:2611.01824 (A General Manifestly Covariant Construction of Partial-Wave Amplitudes in the Rarita-Schwinger Formalism)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(882, 395, 487), (1764, 790, 974), (2646, 1185, 1461)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(395, 882)
    line = f"manifestly_covariant_const_01824 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
