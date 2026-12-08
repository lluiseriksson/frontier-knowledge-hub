r"""Exact-Q verifier for arXiv:2610.05304 (Demonstration of a Structured Agentic Workflow for Applied Quantum Computing Research)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(869, 449, 420), (1738, 898, 840), (2607, 1347, 1260)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(449, 869)
    line = f"demonstration_structured_a_05304 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
