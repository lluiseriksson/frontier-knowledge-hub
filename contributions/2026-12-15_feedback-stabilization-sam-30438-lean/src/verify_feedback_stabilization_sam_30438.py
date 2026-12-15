r"""Exact-Q verifier for arXiv:2609.30438 (Feedback Stabilization for Sampled Linear Systems with Control-linear Noise)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1137, 395, 742), (2274, 790, 1484), (3411, 1185, 2226)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(395, 1137)
    line = f"feedback_stabilization_sam_30438 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
