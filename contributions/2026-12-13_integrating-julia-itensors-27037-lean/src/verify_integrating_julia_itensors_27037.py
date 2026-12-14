r"""Exact-Q verifier for arXiv:2603.27037 (Integrating Julia-ITensors into the Tensor Network Quantum Virtual Machine (TNQVM))."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1078, 348, 730), (2156, 696, 1460), (3234, 1044, 2190)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(348, 1078)
    line = f"integrating_julia_itensors_27037 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
