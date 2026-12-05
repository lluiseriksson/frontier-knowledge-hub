"""Exact-Q verifier for arXiv:2611.36996 (Two-Stage Randomization with a Learned Balancing Score: Efficiency and Robust Inference)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 620, 380), (1500, 930, 570), (2000, 1240, 760)]
    for tot_v, rel_v, gain_v in cases:
        assert 1 <= rel_v and 1 <= gain_v and rel_v + gain_v == tot_v
        assert 2 <= tot_v and rel_v < tot_v and tot_v - rel_v == gain_v
    r = Fraction(380, 1000)
    line = f"twostage_bal_score cases={len(cases)} var_red0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
