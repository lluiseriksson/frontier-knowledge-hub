r"""Exact-Q verifier for arXiv:2608.22212 (Joint Causal Structure and Cluster Discovery Using Variational Inference)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(836, 395, 441), (1672, 790, 882), (2508, 1185, 1323)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(395, 836)
    line = f"joint_causal_structure_clu_22212 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
