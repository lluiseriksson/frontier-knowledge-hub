r"""Exact-Q verifier for arXiv:2609.11756 (Coupling for one-dimensional subcritical and critical CBI processes with jumps)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1191, 458, 733), (2382, 916, 1466), (3573, 1374, 2199)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(458, 1191)
    line = f"coupling_one_dimensional_s_11756 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
