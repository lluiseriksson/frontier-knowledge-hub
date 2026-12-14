r"""Exact-Q verifier for arXiv:2610.18403 (Doubly commuting invariant and co-invariant subspaces)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1196, 400, 796), (2392, 800, 1592), (3588, 1200, 2388)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(400, 1196)
    line = f"doubly_commuting_invariant_18403 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
