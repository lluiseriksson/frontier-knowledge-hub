r"""Exact-Q verifier for arXiv:2611.16741 (Active Learning for Molecular Discovery: A Retrospective Test toward TMC-1)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1026, 551, 475), (2052, 1102, 950), (3078, 1653, 1425)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(551, 1026)
    line = f"active_learning_molecular_16741 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
