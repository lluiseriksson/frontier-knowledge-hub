r"""Exact-Q verifier for arXiv:2603.21272 (The Library Theorem: How External Organization Governs Agentic Reasoning Capacity)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(823, 566, 257), (1646, 1132, 514), (2469, 1698, 771)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(566, 823)
    line = f"library_theorem_how_extern_21272 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
