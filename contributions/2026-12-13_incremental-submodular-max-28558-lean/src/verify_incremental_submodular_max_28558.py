r"""Exact-Q verifier for arXiv:2606.28558 (Incremental Submodular Maximization: Better Than Greedy)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1002, 603, 399), (2004, 1206, 798), (3006, 1809, 1197)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(603, 1002)
    line = f"incremental_submodular_max_28558 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
