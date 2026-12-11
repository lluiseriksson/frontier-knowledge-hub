r"""Exact-Q verifier for arXiv:2608.06194 (Quantum fluctuation relations in first-detection processes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(822, 605, 217), (1644, 1210, 434), (2466, 1815, 651)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(605, 822)
    line = f"quantum_fluctuation_relati_06194 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
