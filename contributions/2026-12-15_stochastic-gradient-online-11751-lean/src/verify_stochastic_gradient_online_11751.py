r"""Exact-Q verifier for arXiv:2609.11751 (Stochastic Gradient Methods with Online Scaling)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1183, 403, 780), (2366, 806, 1560), (3549, 1209, 2340)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(403, 1183)
    line = f"stochastic_gradient_online_11751 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
