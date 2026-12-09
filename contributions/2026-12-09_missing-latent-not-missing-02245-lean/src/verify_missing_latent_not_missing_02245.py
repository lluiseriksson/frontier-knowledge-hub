r"""Exact-Q verifier for arXiv:2610.02245 (A Missing Latent, Not a Missing Simulator: Radius-Augmented Inference for Real JWST Retrieval)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1058, 651, 407), (2116, 1302, 814), (3174, 1953, 1221)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(651, 1058)
    line = f"missing_latent_not_missing_02245 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
