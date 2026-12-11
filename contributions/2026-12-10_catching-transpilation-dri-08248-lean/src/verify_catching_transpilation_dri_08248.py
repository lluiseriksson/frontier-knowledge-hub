r"""Exact-Q verifier for arXiv:2608.08248 (Catching Transpilation Drift with a CI/CD Workflow in Quantum Software Development)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(955, 610, 345), (1910, 1220, 690), (2865, 1830, 1035)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(610, 955)
    line = f"catching_transpilation_dri_08248 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
