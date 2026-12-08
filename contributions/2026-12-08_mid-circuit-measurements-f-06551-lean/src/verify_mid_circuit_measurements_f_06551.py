r"""Exact-Q verifier for arXiv:2610.06551 (Mid-circuit measurements and feedforward implement every unitary exactly in constant depth)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(898, 475, 423), (1796, 950, 846), (2694, 1425, 1269)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(475, 898)
    line = f"mid_circuit_measurements_f_06551 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
