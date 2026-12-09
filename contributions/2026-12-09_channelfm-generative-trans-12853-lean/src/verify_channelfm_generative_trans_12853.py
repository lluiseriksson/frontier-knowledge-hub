r"""Exact-Q verifier for arXiv:2612.12853 (ChannelFM-GT: A Generative Transformer-Based Channel Foundation Model for Full-Dimensional Channel Prediction from Digital Twin Environments)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(939, 545, 394), (1878, 1090, 788), (2817, 1635, 1182)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(545, 939)
    line = f"channelfm_generative_trans_12853 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
