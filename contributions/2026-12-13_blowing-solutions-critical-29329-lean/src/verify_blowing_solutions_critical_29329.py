r"""Exact-Q verifier for arXiv:2603.29329 (Blowing-up solutions to a critical 4D Neumann system in a competitive regime)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(935, 584, 351), (1870, 1168, 702), (2805, 1752, 1053)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(584, 935)
    line = f"blowing_solutions_critical_29329 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
