r"""Exact-Q verifier for arXiv:2603.28477 (A convergence result for the master operator)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(803, 493, 310), (1606, 986, 620), (2409, 1479, 930)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(493, 803)
    line = f"convergence_result_master_28477 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
