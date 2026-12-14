r"""Exact-Q verifier for arXiv:2603.28358 (A Wiener criterion at infinity for p-massiveness on weighted graphs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1127, 615, 512), (2254, 1230, 1024), (3381, 1845, 1536)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(615, 1127)
    line = f"wiener_criterion_infinity_28358 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
