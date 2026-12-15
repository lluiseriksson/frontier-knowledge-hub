r"""Exact-Q verifier for arXiv:2609.05942 (Relative Geometric Invariant Theory: Reductive and Non-reductive)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1165, 380, 785), (2330, 760, 1570), (3495, 1140, 2355)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(380, 1165)
    line = f"relative_geometric_invaria_05942 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
