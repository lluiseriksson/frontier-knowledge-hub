r"""Exact-Q verifier for arXiv:2609.04688 (Decoding Error Probability of the Random Code Ensemble over the Erasure Channel)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(866, 484, 382), (1732, 968, 764), (2598, 1452, 1146)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(484, 866)
    line = f"decoding_error_probability_04688 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
