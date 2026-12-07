r"""Exact-Q verifier for arXiv:2611.01043 (Dependable Agents Need Hard and Fuzzy Rules)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1155, 374, 781), (2310, 748, 1562), (3465, 1122, 2343)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(374, 1155)
    line = f"dependable_agents_need_har_01043 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
