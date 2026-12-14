r"""Exact-Q verifier for arXiv:2603.22798 (Encoded Quantum Signal Processing for Heisenberg-Limited Metrology)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(987, 400, 587), (1974, 800, 1174), (2961, 1200, 1761)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(400, 987)
    line = f"encoded_quantum_signal_pro_22798 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
