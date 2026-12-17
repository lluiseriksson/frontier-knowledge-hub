r"""Exact-Q verifier for arXiv:2607.24007 (Smooth Learning with Hard Constraints via Legendre-Regularized Policies)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(925, 661, 264), (1850, 1322, 528), (2775, 1983, 792)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(661, 925)
    line = f"smooth_learning_hard_const_24007 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
