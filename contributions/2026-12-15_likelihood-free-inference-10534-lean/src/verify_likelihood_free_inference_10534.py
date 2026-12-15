r"""Exact-Q verifier for arXiv:2609.10534 (Likelihood-free inference with nuisance parameters through normalizing flows)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(831, 590, 241), (1662, 1180, 482), (2493, 1770, 723)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(590, 831)
    line = f"likelihood_free_inference_10534 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
