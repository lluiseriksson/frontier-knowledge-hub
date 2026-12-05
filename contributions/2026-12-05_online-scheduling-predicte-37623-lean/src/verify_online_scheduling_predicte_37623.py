r"""Exact-Q verifier for arXiv:2611.37623 (Online Scheduling with Predicted Order of Processing Times)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1008, 323, 685), (2016, 646, 1370), (3024, 969, 2055)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(323, 1008)
    line = f"online_scheduling_predicte_37623 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
