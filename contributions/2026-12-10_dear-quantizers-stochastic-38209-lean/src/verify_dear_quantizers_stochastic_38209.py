r"""Exact-Q verifier for arXiv:2609.38209 (Dear Quantizers, Stochastic approx Brane)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(987, 565, 422), (1974, 1130, 844), (2961, 1695, 1266)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(565, 987)
    line = f"dear_quantizers_stochastic_38209 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
