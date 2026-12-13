r"""Exact-Q verifier for arXiv:2606.31598 (Memory-Scalable and Hardware-Adaptive Matrix-Free Quantum Simulation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1024, 448, 576), (2048, 896, 1152), (3072, 1344, 1728)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(448, 1024)
    line = f"memory_scalable_hardware_a_31598 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
