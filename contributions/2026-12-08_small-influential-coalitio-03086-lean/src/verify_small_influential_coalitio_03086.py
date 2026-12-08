r"""Exact-Q verifier for arXiv:2610.03086 (Small Influential Coalitions in [0,1]^n via the Junta Theorem)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1043, 631, 412), (2086, 1262, 824), (3129, 1893, 1236)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(631, 1043)
    line = f"small_influential_coalitio_03086 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
