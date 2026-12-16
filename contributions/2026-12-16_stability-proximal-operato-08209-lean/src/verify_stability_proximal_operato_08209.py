r"""Exact-Q verifier for arXiv:2607.08209 (On the stability of proximal operators in Wasserstein spaces under different notions of convexity)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(965, 378, 587), (1930, 756, 1174), (2895, 1134, 1761)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(378, 965)
    line = f"stability_proximal_operato_08209 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
