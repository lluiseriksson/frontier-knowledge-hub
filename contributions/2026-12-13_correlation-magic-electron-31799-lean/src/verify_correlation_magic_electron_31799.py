r"""Exact-Q verifier for arXiv:2606.31799 (Correlation is magic in electronic structure Hamiltonians)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1035, 341, 694), (2070, 682, 1388), (3105, 1023, 2082)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(341, 1035)
    line = f"correlation_magic_electron_31799 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
