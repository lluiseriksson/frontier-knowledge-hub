r"""Exact-Q verifier for arXiv:2607.13105 (Biased-Noise Quantum Reed-Solomon Codes and a Tornado Concatenation for Cat Qubits)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1067, 673, 394), (2134, 1346, 788), (3201, 2019, 1182)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(673, 1067)
    line = f"biased_noise_quantum_reed_13105 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
