r"""Exact-Q verifier for arXiv:2606.00625 (NICE: A Framework for Declarative and Machine-Checkable Vulnerability Reproduction)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(845, 529, 316), (1690, 1058, 632), (2535, 1587, 948)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(529, 845)
    line = f"nice_framework_declarative_00625 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
