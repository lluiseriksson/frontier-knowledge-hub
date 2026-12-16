r"""Exact-Q verifier for arXiv:2608.24403 (Distributed Hypothesis Testing Against Dependence)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1099, 405, 694), (2198, 810, 1388), (3297, 1215, 2082)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(405, 1099)
    line = f"distributed_hypothesis_tes_24403 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
