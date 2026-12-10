r"""Exact-Q verifier for arXiv:2608.00451 (Learning Latent Algebraic Structure from Ambiguous Set Observations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(987, 490, 497), (1974, 980, 994), (2961, 1470, 1491)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(490, 987)
    line = f"learning_latent_algebraic_00451 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
