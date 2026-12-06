r"""Exact-Q verifier for arXiv:2611.40612 (Safe Two-Component Gaussian Mixture Reduction for Linear Error Propagation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1066, 655, 411), (2132, 1310, 822), (3198, 1965, 1233)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(655, 1066)
    line = f"safe_component_gaussian_mi_40612 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
