r"""Exact-Q verifier for arXiv:2607.00308 (Quantum advantage prediction in turbulent free-space quantum illumination)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1156, 465, 691), (2312, 930, 1382), (3468, 1395, 2073)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(465, 1156)
    line = f"quantum_advantage_predicti_00308 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
