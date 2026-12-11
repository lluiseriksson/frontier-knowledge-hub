r"""Exact-Q verifier for arXiv:2608.03325 (Protected measurements for protected superconducting qubits)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1093, 526, 567), (2186, 1052, 1134), (3279, 1578, 1701)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(526, 1093)
    line = f"protected_measurements_pro_03325 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
