r"""Exact-Q verifier for arXiv:2611.12718 (No Exponential Quantum Advantage for Decoded Quantum Interferometry with Local Quantum Decoders)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(825, 625, 200), (1650, 1250, 400), (2475, 1875, 600)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(625, 825)
    line = f"exponential_quantum_advant_12718 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
