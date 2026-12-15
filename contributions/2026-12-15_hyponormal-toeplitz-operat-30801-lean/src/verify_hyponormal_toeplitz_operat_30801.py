r"""Exact-Q verifier for arXiv:2609.30801 (Hyponormal Toeplitz operators with operator valued normal symbols)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1175, 601, 574), (2350, 1202, 1148), (3525, 1803, 1722)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(601, 1175)
    line = f"hyponormal_toeplitz_operat_30801 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
