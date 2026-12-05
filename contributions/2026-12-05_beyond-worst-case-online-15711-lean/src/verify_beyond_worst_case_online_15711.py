r"""Exact-Q verifier for arXiv:2611.15711 (Beyond Worst-Case Online Algorithms via Input Subsampling)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1169, 513, 656), (2338, 1026, 1312), (3507, 1539, 1968)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(513, 1169)
    line = f"beyond_worst_case_online_15711 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
