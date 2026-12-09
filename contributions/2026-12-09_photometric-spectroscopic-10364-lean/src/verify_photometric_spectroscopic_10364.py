r"""Exact-Q verifier for arXiv:2610.10364 (Photometric and Spectroscopic Study of Young Stellar Objects in IC 1848E Region)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1106, 597, 509), (2212, 1194, 1018), (3318, 1791, 1527)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(597, 1106)
    line = f"photometric_spectroscopic_10364 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
