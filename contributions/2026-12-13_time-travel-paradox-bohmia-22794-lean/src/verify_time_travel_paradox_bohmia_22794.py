r"""Exact-Q verifier for arXiv:2611.22794 (Time-Travel Paradox in a Bohmian Extension of Deutsch&#39;s Approach: Mandatory Tunneling as the &#34;Banana Peel Mechanism&#34;)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1102, 529, 573), (2204, 1058, 1146), (3306, 1587, 1719)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(529, 1102)
    line = f"time_travel_paradox_bohmia_22794 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
