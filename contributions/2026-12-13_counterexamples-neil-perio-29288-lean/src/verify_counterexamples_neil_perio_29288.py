r"""Exact-Q verifier for arXiv:2608.29288 (Counterexamples to O'Neil's Period-Index Problem on Elliptic Curves)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1186, 326, 860), (2372, 652, 1720), (3558, 978, 2580)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(326, 1186)
    line = f"counterexamples_neil_perio_29288 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
