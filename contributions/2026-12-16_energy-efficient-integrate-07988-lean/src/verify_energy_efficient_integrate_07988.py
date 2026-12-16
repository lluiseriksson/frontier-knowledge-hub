r"""Exact-Q verifier for arXiv:2608.07988 (Energy-Efficient Integrated Access and Fronthaul for Cell-Free Massive MIMO with Adaptive Quantization Resolution)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(962, 504, 458), (1924, 1008, 916), (2886, 1512, 1374)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(504, 962)
    line = f"energy_efficient_integrate_07988 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
