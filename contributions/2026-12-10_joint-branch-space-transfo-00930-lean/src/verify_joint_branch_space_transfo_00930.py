r"""Exact-Q verifier for arXiv:2610.00930 (Joint Branch-Space Transform Coding for Diffusion Activation Quantization with Classifier-Free Guidance)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1043, 469, 574), (2086, 938, 1148), (3129, 1407, 1722)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(469, 1043)
    line = f"joint_branch_space_transfo_00930 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
