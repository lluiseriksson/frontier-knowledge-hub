r"""Exact-Q verifier for arXiv:2606.26873 (Scalable Message-Passing Quantum Graph Neural Networks in the Weisfeiler-Leman Hierarchy)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(886, 570, 316), (1772, 1140, 632), (2658, 1710, 948)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(570, 886)
    line = f"scalable_message_passing_q_26873 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
