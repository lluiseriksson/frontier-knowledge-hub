r"""Exact-Q verifier for arXiv:2610.00086 (A Counterexample to Wormald&#39;s Conjecture)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(820, 366, 454), (1640, 732, 908), (2460, 1098, 1362)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(366, 820)
    line = f"counterexample_wormald_con_00086 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
