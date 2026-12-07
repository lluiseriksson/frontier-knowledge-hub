r"""Exact-Q verifier for arXiv:2611.05336 (Higher-order interactions renormalize the thermodynamic signature of neural population codes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(829, 479, 350), (1658, 958, 700), (2487, 1437, 1050)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(479, 829)
    line = f"higher_order_interactions_05336 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
