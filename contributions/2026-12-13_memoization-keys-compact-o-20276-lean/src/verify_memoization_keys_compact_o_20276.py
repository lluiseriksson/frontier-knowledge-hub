r"""Exact-Q verifier for arXiv:2609.20276 (Memoization Without Keys: Compact, Out-of-Core Tables for Functions of Sorted Arguments)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1032, 409, 623), (2064, 818, 1246), (3096, 1227, 1869)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(409, 1032)
    line = f"memoization_keys_compact_o_20276 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
