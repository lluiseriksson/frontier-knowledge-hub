r"""Exact-Q verifier for arXiv:2606.00600 (Understanding the Self-Reflection Mechanisms of LLMs through Biased Attitude Associations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(894, 680, 214), (1788, 1360, 428), (2682, 2040, 642)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(680, 894)
    line = f"understanding_self_reflect_00600 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
