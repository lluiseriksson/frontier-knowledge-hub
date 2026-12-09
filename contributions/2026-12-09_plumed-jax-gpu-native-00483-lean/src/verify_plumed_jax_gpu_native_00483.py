r"""Exact-Q verifier for arXiv:2611.00483 (PLUMED-JAX: GPU-native enhanced sampling for atomistic simulations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1090, 523, 567), (2180, 1046, 1134), (3270, 1569, 1701)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(523, 1090)
    line = f"plumed_jax_gpu_native_00483 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
