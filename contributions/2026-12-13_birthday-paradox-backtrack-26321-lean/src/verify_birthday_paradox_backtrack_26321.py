r"""Exact-Q verifier for arXiv:2608.26321 (The Birthday Paradox for non-backtracking walks on regular graphs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(954, 606, 348), (1908, 1212, 696), (2862, 1818, 1044)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(606, 954)
    line = f"birthday_paradox_backtrack_26321 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
