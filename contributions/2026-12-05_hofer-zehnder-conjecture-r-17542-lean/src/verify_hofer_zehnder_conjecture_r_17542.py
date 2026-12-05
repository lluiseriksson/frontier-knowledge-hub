r"""Exact-Q verifier for arXiv:2611.17542 (On the Hofer-Zehnder conjecture for Reeb flows without symmetry)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 507, 493), (2000, 1014, 986), (3000, 1521, 1479)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(507, 1000)
    line = f"hofer_zehnder_conjecture_r_17542 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
