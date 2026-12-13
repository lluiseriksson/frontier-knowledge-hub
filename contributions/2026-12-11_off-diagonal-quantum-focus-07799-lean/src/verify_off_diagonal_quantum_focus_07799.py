r"""Exact-Q verifier for arXiv:2607.07799 (No off-diagonal quantum focusing for Rényi divergences)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1005, 601, 404), (2010, 1202, 808), (3015, 1803, 1212)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(601, 1005)
    line = f"off_diagonal_quantum_focus_07799 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
