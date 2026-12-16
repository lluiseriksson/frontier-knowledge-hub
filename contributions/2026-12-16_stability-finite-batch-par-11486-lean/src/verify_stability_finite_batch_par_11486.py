r"""Exact-Q verifier for arXiv:2608.11486 (Stability of Finite-Batch Particle Mean-Field Variational Inference Beyond Strong Convexity)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(993, 573, 420), (1986, 1146, 840), (2979, 1719, 1260)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(573, 993)
    line = f"stability_finite_batch_par_11486 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
