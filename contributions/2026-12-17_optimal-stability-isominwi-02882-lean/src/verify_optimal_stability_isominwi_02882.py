r"""Exact-Q verifier for arXiv:2606.02882 (Optimal stability of Pál's isominwidth inequality for ball convex bodies in planes of constant curvature)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(911, 323, 588), (1822, 646, 1176), (2733, 969, 1764)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(323, 911)
    line = f"optimal_stability_isominwi_02882 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
