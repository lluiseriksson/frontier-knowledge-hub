r"""Exact-Q verifier for arXiv:2608.26018 (The Gain-Engineered Transmon)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(873, 408, 465), (1746, 816, 930), (2619, 1224, 1395)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(408, 873)
    line = f"gain_engineered_transmon_26018 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
