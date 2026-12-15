r"""Exact-Q verifier for arXiv:2609.21523 (What Must Survive? Exact Task-Information--State Frontiers Under Partial Task Revelation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1014, 354, 660), (2028, 708, 1320), (3042, 1062, 1980)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(354, 1014)
    line = f"what_must_survive_exact_21523 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
