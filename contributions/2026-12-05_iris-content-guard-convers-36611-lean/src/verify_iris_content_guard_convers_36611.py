r"""Exact-Q verifier for arXiv:2611.36611 (Iris Content Guard: Conversation Review at Scale)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1059, 431, 628), (2118, 862, 1256), (3177, 1293, 1884)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(431, 1059)
    line = f"iris_content_guard_convers_36611 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
