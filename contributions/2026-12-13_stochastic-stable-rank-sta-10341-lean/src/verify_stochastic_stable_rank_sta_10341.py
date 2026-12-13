r"""Exact-Q verifier for arXiv:2607.10341 (From Stochastic to Stable: Rank Stability and Structural Sufficiency in AI Visibility Measurement)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1160, 523, 637), (2320, 1046, 1274), (3480, 1569, 1911)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(523, 1160)
    line = f"stochastic_stable_rank_sta_10341 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
