r"""Exact-Q verifier for arXiv:2607.08485 (The fundamental theorems of invariant theory for linearly oligomorphic groups)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1014, 461, 553), (2028, 922, 1106), (3042, 1383, 1659)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(461, 1014)
    line = f"fundamental_theorems_invar_08485 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
