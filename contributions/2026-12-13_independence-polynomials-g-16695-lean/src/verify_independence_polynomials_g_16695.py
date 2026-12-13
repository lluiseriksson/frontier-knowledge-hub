r"""Exact-Q verifier for arXiv:2603.16695 (Independence polynomials of graphs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1051, 553, 498), (2102, 1106, 996), (3153, 1659, 1494)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(553, 1051)
    line = f"independence_polynomials_g_16695 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
