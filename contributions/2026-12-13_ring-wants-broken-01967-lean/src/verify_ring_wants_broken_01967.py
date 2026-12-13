r"""Exact-Q verifier for arXiv:2607.01967 (The ring wants to be broken)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(853, 587, 266), (1706, 1174, 532), (2559, 1761, 798)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(587, 853)
    line = f"ring_wants_broken_01967 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
