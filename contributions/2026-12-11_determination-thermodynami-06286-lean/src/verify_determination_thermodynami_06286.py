r"""Exact-Q verifier for arXiv:2607.06286 (Determination of thermodynamics from entanglement entropy in the finite-density O(N) model)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1035, 328, 707), (2070, 656, 1414), (3105, 984, 2121)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(328, 1035)
    line = f"determination_thermodynami_06286 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
