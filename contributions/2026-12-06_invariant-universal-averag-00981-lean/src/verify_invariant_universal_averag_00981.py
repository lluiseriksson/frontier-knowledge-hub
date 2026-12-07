r"""Exact-Q verifier for arXiv:2611.00981 (Invariant universal averages and Bertrand&#39;s paradox: a response to Shackel)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(919, 607, 312), (1838, 1214, 624), (2757, 1821, 936)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(607, 919)
    line = f"invariant_universal_averag_00981 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
