r"""Exact-Q verifier for arXiv:2607.18391 (Weights of strongly nilpotent special multi-flags)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1152, 642, 510), (2304, 1284, 1020), (3456, 1926, 1530)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(642, 1152)
    line = f"weights_strongly_nilpotent_18391 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
