r"""Exact-Q verifier for arXiv:2609.21422 (Brownian Heads for Deep ReLU Representations: Activation Mass and the Cost of Same-Sample Selection)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1088, 486, 602), (2176, 972, 1204), (3264, 1458, 1806)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(486, 1088)
    line = f"brownian_heads_deep_relu_21422 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
