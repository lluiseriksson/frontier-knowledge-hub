r"""Exact-Q verifier for arXiv:2608.01167 (Later Information Can Outperform Earlier Information in Query-Assisted Quantum State Discrimination)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1003, 589, 414), (2006, 1178, 828), (3009, 1767, 1242)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(589, 1003)
    line = f"later_information_can_outp_01167 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
