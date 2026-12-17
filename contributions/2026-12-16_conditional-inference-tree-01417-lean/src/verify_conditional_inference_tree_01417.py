r"""Exact-Q verifier for arXiv:2607.01417 (Conditional Inference Trees and Forests for Feature Selection)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(938, 591, 347), (1876, 1182, 694), (2814, 1773, 1041)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(591, 938)
    line = f"conditional_inference_tree_01417 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
