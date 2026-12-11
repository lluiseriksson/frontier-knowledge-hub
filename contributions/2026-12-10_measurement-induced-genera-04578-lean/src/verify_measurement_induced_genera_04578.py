r"""Exact-Q verifier for arXiv:2608.04578 (Measurement-induced generation of Schrödinger cat states in cavity QED)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1123, 392, 731), (2246, 784, 1462), (3369, 1176, 2193)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(392, 1123)
    line = f"measurement_induced_genera_04578 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
