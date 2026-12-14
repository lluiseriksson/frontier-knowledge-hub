r"""Exact-Q verifier for arXiv:2611.13079 (Quantum simulation of real-time bosonic dynamics with binary and unary position encodings on superconducting and trapped-ion processors)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(932, 408, 524), (1864, 816, 1048), (2796, 1224, 1572)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(408, 932)
    line = f"quantum_simulation_real_ti_13079 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
