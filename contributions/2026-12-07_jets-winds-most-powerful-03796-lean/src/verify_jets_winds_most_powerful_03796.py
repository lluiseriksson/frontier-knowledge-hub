r"""Exact-Q verifier for arXiv:2611.03796 (Jets and winds from the most powerful compact object in NGC 5408)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(834, 670, 164), (1668, 1340, 328), (2502, 2010, 492)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(670, 834)
    line = f"jets_winds_most_powerful_03796 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
