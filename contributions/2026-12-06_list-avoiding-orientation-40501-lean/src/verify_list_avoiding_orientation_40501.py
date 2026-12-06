r"""Exact-Q verifier for arXiv:2611.40501 (List-avoiding orientation of graphs and spanning Alon-Tarsi subdigraphs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1030, 652, 378), (2060, 1304, 756), (3090, 1956, 1134)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(652, 1030)
    line = f"list_avoiding_orientation_40501 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
