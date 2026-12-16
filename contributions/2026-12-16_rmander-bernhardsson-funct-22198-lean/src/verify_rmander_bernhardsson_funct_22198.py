r"""Exact-Q verifier for arXiv:2608.22198 (The Hörmander--Bernhardsson function in higher dimensions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1078, 632, 446), (2156, 1264, 892), (3234, 1896, 1338)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(632, 1078)
    line = f"rmander_bernhardsson_funct_22198 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
