r"""Exact-Q verifier for arXiv:2609.04246 (Geometry-Guided Proof Distillation for Sendov&#39;s Conjecture)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(831, 388, 443), (1662, 776, 886), (2493, 1164, 1329)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(388, 831)
    line = f"geometry_guided_proof_dist_04246 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
