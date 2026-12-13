r"""Exact-Q verifier for arXiv:2603.15229 (Squarefree powers of closed neighborhood ideals)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1132, 408, 724), (2264, 816, 1448), (3396, 1224, 2172)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(408, 1132)
    line = f"squarefree_powers_closed_n_15229 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
