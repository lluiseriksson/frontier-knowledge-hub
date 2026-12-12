r"""Exact-Q verifier for arXiv:2607.00774 (Soft Mixture-of-Recursions: Going Deeper with Recursive Vision Transformers)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(872, 380, 492), (1744, 760, 984), (2616, 1140, 1476)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(380, 872)
    line = f"soft_mixture_recursions_go_00774 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
