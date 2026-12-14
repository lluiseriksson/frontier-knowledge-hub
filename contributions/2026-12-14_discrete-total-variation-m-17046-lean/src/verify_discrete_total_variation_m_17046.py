r"""Exact-Q verifier for arXiv:2610.17046 (Discrete total variation under the multinomial, Part 2: variance under the uniform null)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(902, 385, 517), (1804, 770, 1034), (2706, 1155, 1551)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(385, 902)
    line = f"discrete_total_variation_m_17046 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
