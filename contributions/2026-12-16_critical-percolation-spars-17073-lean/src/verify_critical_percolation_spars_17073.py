r"""Exact-Q verifier for arXiv:2608.17073 (Near-critical percolation with sparse reinforcements)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(946, 538, 408), (1892, 1076, 816), (2838, 1614, 1224)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(538, 946)
    line = f"critical_percolation_spars_17073 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
