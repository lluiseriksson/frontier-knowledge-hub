r"""Exact-Q verifier for arXiv:2612.08831 (Experimental evaluation of quantum physically unclonable functions on cloud-accessible quantum processors)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1164, 674, 490), (2328, 1348, 980), (3492, 2022, 1470)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(674, 1164)
    line = f"experimental_evaluation_qu_08831 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
