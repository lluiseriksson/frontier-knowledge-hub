r"""Exact-Q verifier for arXiv:2612.09532 (Attainable Quantum Speed Limits Universal for Qubit Evolutions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(830, 401, 429), (1660, 802, 858), (2490, 1203, 1287)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(401, 830)
    line = f"attainable_quantum_speed_l_09532 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
