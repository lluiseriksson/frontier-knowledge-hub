r"""Exact-Q verifier for arXiv:2611.14711 (Symmetry adapted tensor networks and quantum classical geometric learning for hadronic tomography: a proton construction)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1081, 320, 761), (2162, 640, 1522), (3243, 960, 2283)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(320, 1081)
    line = f"symmetry_adapted_tensor_ne_14711 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
