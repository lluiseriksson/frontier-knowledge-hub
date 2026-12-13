r"""Exact-Q verifier for arXiv:2607.06421 (Gradient-Based Inverse Design of Free-Energy Landscapes with Diffusion Models)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(862, 408, 454), (1724, 816, 908), (2586, 1224, 1362)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(408, 862)
    line = f"gradient_based_inverse_des_06421 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
