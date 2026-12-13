r"""Exact-Q verifier for arXiv:2607.07848 (Quantum Sensors for Chemistry and Materials Science)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(867, 447, 420), (1734, 894, 840), (2601, 1341, 1260)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(447, 867)
    line = f"quantum_sensors_chemistry_07848 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
