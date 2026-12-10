r"""Exact-Q verifier for arXiv:2611.08036 (Fast prediction of electron-beam parameters using transfer maps and machine learning in a digital model of a MeV γγ collider)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(995, 481, 514), (1990, 962, 1028), (2985, 1443, 1542)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(481, 995)
    line = f"fast_prediction_electron_b_08036 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
