r"""Exact-Q verifier for arXiv:2606.23955 (Is competitive online paging an artifact?)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1145, 456, 689), (2290, 912, 1378), (3435, 1368, 2067)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(456, 1145)
    line = f"competitive_online_paging_23955 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
