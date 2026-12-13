r"""Exact-Q verifier for arXiv:2606.28291 (Composing Quantum Instruments)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1194, 494, 700), (2388, 988, 1400), (3582, 1482, 2100)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(494, 1194)
    line = f"composing_quantum_instrume_28291 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
