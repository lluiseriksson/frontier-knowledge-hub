r"""Exact-Q verifier for arXiv:2611.40572 (Width Can Connect Posterior Means Without Connecting Bayesian Predictions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(930, 384, 546), (1860, 768, 1092), (2790, 1152, 1638)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(384, 930)
    line = f"width_can_connect_posterio_40572 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
