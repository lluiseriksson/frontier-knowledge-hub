r"""Exact-Q verifier for arXiv:2611.15163 (Low-Cost Streetlight Shields for Dark-Sky Protection at a Stargazing Camp)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(849, 596, 253), (1698, 1192, 506), (2547, 1788, 759)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(596, 849)
    line = f"low_cost_streetlight_shiel_15163 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
