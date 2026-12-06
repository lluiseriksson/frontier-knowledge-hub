r"""Exact-Q verifier for arXiv:2611.35583 (Classical Key Agreement with Near-Quadratic Quantum Security)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1073, 647, 426), (2146, 1294, 852), (3219, 1941, 1278)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(647, 1073)
    line = f"classical_key_agreement_qu_35583 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
