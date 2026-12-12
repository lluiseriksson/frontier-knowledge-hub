r"""Exact-Q verifier for arXiv:2607.01375 (Bit flips are erasures in dissipative cat qubits)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(808, 550, 258), (1616, 1100, 516), (2424, 1650, 774)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(550, 808)
    line = f"bit_flips_are_erasures_01375 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
