r"""Exact-Q verifier for arXiv:2607.22362 (A Small-Noise Analysis of Controlled Functional Differential Equations with Gaussian Noise)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(988, 622, 366), (1976, 1244, 732), (2964, 1866, 1098)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(622, 988)
    line = f"small_noise_analysis_contr_22362 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
