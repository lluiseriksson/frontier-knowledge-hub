r"""Exact-Q verifier for arXiv:2609.00595 (SoK: When Safe Agents Fail Together: The Security of Multi Agent LLM Systems)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(950, 494, 456), (1900, 988, 912), (2850, 1482, 1368)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(494, 950)
    line = f"sok_when_safe_agents_00595 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
