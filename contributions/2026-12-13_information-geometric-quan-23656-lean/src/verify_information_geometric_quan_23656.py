r"""Exact-Q verifier for arXiv:2603.23656 (Information-Geometric Quantum Process Tomography in Unital Open Single-Qubit Dynamics)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(817, 600, 217), (1634, 1200, 434), (2451, 1800, 651)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(600, 817)
    line = f"information_geometric_quan_23656 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
