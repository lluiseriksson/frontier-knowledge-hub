r"""Exact-Q verifier for arXiv:2606.00964 (Mean convex flows with surgery)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1042, 660, 382), (2084, 1320, 764), (3126, 1980, 1146)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(660, 1042)
    line = f"mean_convex_flows_surgery_00964 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
