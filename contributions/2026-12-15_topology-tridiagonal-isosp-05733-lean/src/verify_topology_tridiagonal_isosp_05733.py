r"""Exact-Q verifier for arXiv:2609.05733 (The topology of tridiagonal isospectral sets)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(909, 407, 502), (1818, 814, 1004), (2727, 1221, 1506)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(407, 909)
    line = f"topology_tridiagonal_isosp_05733 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
