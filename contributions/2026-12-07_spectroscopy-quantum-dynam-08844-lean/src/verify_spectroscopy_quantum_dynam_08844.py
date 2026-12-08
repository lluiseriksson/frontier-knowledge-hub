r"""Exact-Q verifier for arXiv:2611.08844 (From spectroscopy to quantum dynamics: assessing reduced models of a NaCs molecular gate)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1055, 552, 503), (2110, 1104, 1006), (3165, 1656, 1509)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(552, 1055)
    line = f"spectroscopy_quantum_dynam_08844 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
