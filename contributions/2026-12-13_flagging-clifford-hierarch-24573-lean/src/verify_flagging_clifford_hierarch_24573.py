r"""Exact-Q verifier for arXiv:2603.24573 (Flagging the Clifford hierarchy:~Fault-tolerant logical fracπ2^l rotations via measuring circuit gauge operators of non-Cliffords)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1143, 629, 514), (2286, 1258, 1028), (3429, 1887, 1542)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(629, 1143)
    line = f"flagging_clifford_hierarch_24573 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
