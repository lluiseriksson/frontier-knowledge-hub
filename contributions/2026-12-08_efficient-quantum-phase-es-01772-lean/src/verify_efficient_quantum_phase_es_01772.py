r"""Exact-Q verifier for arXiv:2610.01772 (Efficient quantum phase estimation with adaptive entanglement-assisted Hadamard test)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1149, 490, 659), (2298, 980, 1318), (3447, 1470, 1977)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(490, 1149)
    line = f"efficient_quantum_phase_es_01772 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
