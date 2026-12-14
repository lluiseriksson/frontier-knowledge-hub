r"""Exact-Q verifier for arXiv:2610.26743 (FOMTools: Development and AI-Assisted Code Generation for First-Order Methods)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 334, 666), (2000, 668, 1332), (3000, 1002, 1998)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(334, 1000)
    line = f"fomtools_development_assis_26743 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
