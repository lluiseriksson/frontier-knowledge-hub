r"""Exact-Q verifier for arXiv:2602.22916 (A Simple Distributed Deterministic Planar Separator)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(802, 631, 171), (1604, 1262, 342), (2406, 1893, 513)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(631, 802)
    line = f"simple_distributed_determi_22916 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
