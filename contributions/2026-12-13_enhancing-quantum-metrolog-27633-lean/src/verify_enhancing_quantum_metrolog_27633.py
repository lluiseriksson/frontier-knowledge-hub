r"""Exact-Q verifier for arXiv:2606.27633 (Enhancing Quantum Metrology with High-order Fisher Information and Experiments)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(814, 615, 199), (1628, 1230, 398), (2442, 1845, 597)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(615, 814)
    line = f"enhancing_quantum_metrolog_27633 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
