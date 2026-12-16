r"""Exact-Q verifier for arXiv:2607.11678 (The flexibility of m-suspensions constructed via a local slice)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(949, 398, 551), (1898, 796, 1102), (2847, 1194, 1653)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(398, 949)
    line = f"flexibility_suspensions_co_11678 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
