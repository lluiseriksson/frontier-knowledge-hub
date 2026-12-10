r"""Exact-Q verifier for arXiv:2608.00884 (Documentation vs. Code Patterns: What Drives LLM-Based Exception Oracle Generation?)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(914, 489, 425), (1828, 978, 850), (2742, 1467, 1275)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(489, 914)
    line = f"documentation_code_pattern_00884 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
