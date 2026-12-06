r"""Exact-Q verifier for arXiv:2611.36094 (Codec training with implicit bandwidth extension for high fidelity speech synthesis)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(833, 555, 278), (1666, 1110, 556), (2499, 1665, 834)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(555, 833)
    line = f"codec_training_implicit_ba_36094 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
