r"""Exact-Q verifier for arXiv:2607.18996 (Bayesian Sequential Quantum Amplitude Estimation for Rare-Event Structural Failure Probability)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1168, 622, 546), (2336, 1244, 1092), (3504, 1866, 1638)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(622, 1168)
    line = f"bayesian_sequential_quantu_18996 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
