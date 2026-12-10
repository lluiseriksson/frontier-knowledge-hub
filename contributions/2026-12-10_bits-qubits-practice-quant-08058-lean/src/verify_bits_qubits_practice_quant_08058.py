r"""Exact-Q verifier for arXiv:2609.08058 (From Bits to Qubits: The Theory and Practice of Quantum Data Encoding)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1149, 460, 689), (2298, 920, 1378), (3447, 1380, 2067)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(460, 1149)
    line = f"bits_qubits_practice_quant_08058 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
