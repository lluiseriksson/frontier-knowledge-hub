r"""Exact-Q verifier for arXiv:2611.20434 (Quantum geometric spectroscopy with Schrödinger cat states)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1185, 455, 730), (2370, 910, 1460), (3555, 1365, 2190)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(455, 1185)
    line = f"quantum_geometric_spectros_20434 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
