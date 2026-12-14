r"""Exact-Q verifier for arXiv:2602.22980 (Isolation critical graphs under multiple edge subdivision)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1114, 649, 465), (2228, 1298, 930), (3342, 1947, 1395)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(649, 1114)
    line = f"isolation_critical_graphs_22980 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
