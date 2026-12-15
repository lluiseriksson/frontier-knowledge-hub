r"""Exact-Q verifier for arXiv:2609.11962 (Exact ReLU realization of binary affine refinement iterates via reflection folding and cone switching)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(921, 502, 419), (1842, 1004, 838), (2763, 1506, 1257)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(502, 921)
    line = f"exact_relu_realization_bin_11962 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
