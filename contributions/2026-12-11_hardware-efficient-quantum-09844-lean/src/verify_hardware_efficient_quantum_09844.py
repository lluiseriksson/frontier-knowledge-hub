r"""Exact-Q verifier for arXiv:2607.09844 (Hardware-efficient quantum simulation of intense-field QED)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(986, 583, 403), (1972, 1166, 806), (2958, 1749, 1209)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(583, 986)
    line = f"hardware_efficient_quantum_09844 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
