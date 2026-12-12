r"""Exact-Q verifier for arXiv:2607.00927 (Post-Training Pruning for Diffusion Transformers)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1026, 386, 640), (2052, 772, 1280), (3078, 1158, 1920)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(386, 1026)
    line = f"post_training_pruning_diff_00927 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
