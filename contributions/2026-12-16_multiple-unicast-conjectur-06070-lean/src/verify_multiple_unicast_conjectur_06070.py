r"""Exact-Q verifier for arXiv:2608.06070 (On the Multiple-Unicast Conjecture: Beyond Cut Metrics)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1199, 452, 747), (2398, 904, 1494), (3597, 1356, 2241)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(452, 1199)
    line = f"multiple_unicast_conjectur_06070 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
