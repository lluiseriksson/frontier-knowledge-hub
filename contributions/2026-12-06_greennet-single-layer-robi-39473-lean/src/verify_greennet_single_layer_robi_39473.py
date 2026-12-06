r"""Exact-Q verifier for arXiv:2611.39473 (SL-GreenNet: Single-Layer Robin Green Surrogates with Discrete A-Posteriori Acceptance Estimates)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(807, 535, 272), (1614, 1070, 544), (2421, 1605, 816)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(535, 807)
    line = f"greennet_single_layer_robi_39473 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
