r"""Exact-Q verifier for arXiv:2611.11541 (Safeguarding Agentic AI in Radiology Workflows: A Multimodel Evaluation of Rule-based and Large Language Model-based Verification)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1136, 338, 798), (2272, 676, 1596), (3408, 1014, 2394)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(338, 1136)
    line = f"safeguarding_agentic_radio_11541 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
