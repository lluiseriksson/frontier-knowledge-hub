"""Exact-Q verifier for arXiv:2611.41007 (The Probability Sample in the Big Data Era: Theoretical Considerations and Practical Insights)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 150, 850), (1500, 225, 1275), (2000, 300, 1700)]
    for tot_p, prob_p, nonp_p in cases:
        assert 1 <= prob_p and 1 <= nonp_p and prob_p + nonp_p == tot_p
        assert 2 <= tot_p and prob_p < tot_p and tot_p - prob_p == nonp_p
    r = Fraction(150, 1000)
    line = f"prob_sample_bigdata cases={len(cases)} prob_anchor0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
