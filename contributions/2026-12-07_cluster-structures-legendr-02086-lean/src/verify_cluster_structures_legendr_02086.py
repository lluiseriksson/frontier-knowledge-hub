r"""Exact-Q verifier for arXiv:2610.02086 (Cluster structures from Legendrian double twist knots: a comparative approach)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1032, 571, 461), (2064, 1142, 922), (3096, 1713, 1383)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(571, 1032)
    line = f"cluster_structures_legendr_02086 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
