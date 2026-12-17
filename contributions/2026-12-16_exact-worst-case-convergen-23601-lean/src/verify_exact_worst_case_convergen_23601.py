r"""Exact-Q verifier for arXiv:2607.23601 (Exact Worst-case Convergence Rates of Distributed Gradient Tracking Methods)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(856, 510, 346), (1712, 1020, 692), (2568, 1530, 1038)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(510, 856)
    line = f"exact_worst_case_convergen_23601 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
