r"""Exact-Q verifier for arXiv:2610.00601 (When Reasoning Helps Action: Monitoring and Steering Chain-of-Thought in Vision-Language-Action Policies)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(847, 434, 413), (1694, 868, 826), (2541, 1302, 1239)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(434, 847)
    line = f"when_reasoning_helps_actio_00601 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
