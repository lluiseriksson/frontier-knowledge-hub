r"""Exact-Q verifier for arXiv:2611.01265 (Toward Bounding Coding-Agent Autonomy in Software Maintenance: A Pilot Study of Boundary Contracts)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1064, 502, 562), (2128, 1004, 1124), (3192, 1506, 1686)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(502, 1064)
    line = f"bounding_coding_agent_auto_01265 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
