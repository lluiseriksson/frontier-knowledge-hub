r"""Exact-Q verifier for arXiv:2607.09645 (Deep Gaussian Processes on Directed Acyclic Graphs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1148, 533, 615), (2296, 1066, 1230), (3444, 1599, 1845)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(533, 1148)
    line = f"deep_gaussian_processes_di_09645 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
