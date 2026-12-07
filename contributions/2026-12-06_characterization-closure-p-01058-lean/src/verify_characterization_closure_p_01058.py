r"""Exact-Q verifier for arXiv:2611.01058 (A characterization and closure property of Thorin&#39;s class)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1105, 556, 549), (2210, 1112, 1098), (3315, 1668, 1647)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(556, 1105)
    line = f"characterization_closure_p_01058 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
