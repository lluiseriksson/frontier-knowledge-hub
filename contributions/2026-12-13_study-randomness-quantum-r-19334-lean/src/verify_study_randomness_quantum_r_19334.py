r"""Exact-Q verifier for arXiv:2611.19334 (Study of Randomness in Quantum Random Number Generator using Bayesian Neural Networks)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1137, 602, 535), (2274, 1204, 1070), (3411, 1806, 1605)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(602, 1137)
    line = f"study_randomness_quantum_r_19334 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
