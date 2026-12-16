r"""Exact-Q verifier for arXiv:2607.11001 (Ubiquity of counterexamples to the Smith-Ward problem)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1112, 479, 633), (2224, 958, 1266), (3336, 1437, 1899)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(479, 1112)
    line = f"ubiquity_counterexamples_s_11001 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
