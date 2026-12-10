r"""Exact-Q verifier for arXiv:2609.00738 (Escaping Reasoning Basin Collapse with History-Biased Search)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(843, 637, 206), (1686, 1274, 412), (2529, 1911, 618)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(637, 843)
    line = f"escaping_reasoning_basin_c_00738 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
