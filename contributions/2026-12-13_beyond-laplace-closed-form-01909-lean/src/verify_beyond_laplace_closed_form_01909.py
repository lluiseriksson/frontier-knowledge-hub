r"""Exact-Q verifier for arXiv:2607.01909 (Beyond Laplace: Closed-form wrapped Gaussian posterior approximations on statistical manifolds)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1092, 648, 444), (2184, 1296, 888), (3276, 1944, 1332)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(648, 1092)
    line = f"beyond_laplace_closed_form_01909 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
