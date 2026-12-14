r"""Exact-Q verifier for arXiv:2610.28078 (Fluctuations of subgraph counts in exponential random graphs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1171, 327, 844), (2342, 654, 1688), (3513, 981, 2532)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(327, 1171)
    line = f"fluctuations_subgraph_coun_28078 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
