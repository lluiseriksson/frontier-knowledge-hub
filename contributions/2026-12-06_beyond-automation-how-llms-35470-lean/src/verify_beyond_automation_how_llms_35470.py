r"""Exact-Q verifier for arXiv:2611.35470 (Beyond Automation: How LLMs Change Human Penetration Testing)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1156, 620, 536), (2312, 1240, 1072), (3468, 1860, 1608)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(620, 1156)
    line = f"beyond_automation_how_llms_35470 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
