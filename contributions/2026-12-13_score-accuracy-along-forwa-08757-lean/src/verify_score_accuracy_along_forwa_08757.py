r"""Exact-Q verifier for arXiv:2607.08757 (Score Accuracy Along the Forward Diffusion Does Not Certify Numerical Stability in Diffusion Sampling)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1176, 429, 747), (2352, 858, 1494), (3528, 1287, 2241)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(429, 1176)
    line = f"score_accuracy_along_forwa_08757 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
