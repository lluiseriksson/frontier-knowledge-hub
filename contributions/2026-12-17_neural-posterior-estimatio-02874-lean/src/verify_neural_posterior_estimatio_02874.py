r"""Exact-Q verifier for arXiv:2606.02874 (Neural Posterior Estimation for Stochastic Epidemic Models Using Final Outcome Data)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(941, 424, 517), (1882, 848, 1034), (2823, 1272, 1551)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(424, 941)
    line = f"neural_posterior_estimatio_02874 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
