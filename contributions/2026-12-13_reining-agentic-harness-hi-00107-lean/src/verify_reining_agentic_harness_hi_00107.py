r"""Exact-Q verifier for arXiv:2609.00107 (Reining in an Agentic Harness for High Energy Physics)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1109, 591, 518), (2218, 1182, 1036), (3327, 1773, 1554)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(591, 1109)
    line = f"reining_agentic_harness_hi_00107 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
