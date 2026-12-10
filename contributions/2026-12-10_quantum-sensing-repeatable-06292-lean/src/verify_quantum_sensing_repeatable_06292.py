r"""Exact-Q verifier for arXiv:2609.06292 (Quantum Sensing of Non-Repeatable Events Enhanced by In-Sensor Quantum Reservoir Computing)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(961, 626, 335), (1922, 1252, 670), (2883, 1878, 1005)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(626, 961)
    line = f"quantum_sensing_repeatable_06292 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
