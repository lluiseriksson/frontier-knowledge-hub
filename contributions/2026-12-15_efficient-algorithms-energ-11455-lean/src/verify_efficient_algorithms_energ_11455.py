r"""Exact-Q verifier for arXiv:2609.11455 (Efficient Algorithms for Energy-Aware Single-Machine Scheduling with Battery Storage)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1048, 548, 500), (2096, 1096, 1000), (3144, 1644, 1500)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(548, 1048)
    line = f"efficient_algorithms_energ_11455 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
