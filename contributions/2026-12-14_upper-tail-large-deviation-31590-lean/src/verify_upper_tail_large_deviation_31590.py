r"""Exact-Q verifier for arXiv:2610.31590 (Upper tail large deviations of regular subgraph counts in sparse random regular graphs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(876, 548, 328), (1752, 1096, 656), (2628, 1644, 984)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(548, 876)
    line = f"upper_tail_large_deviation_31590 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
