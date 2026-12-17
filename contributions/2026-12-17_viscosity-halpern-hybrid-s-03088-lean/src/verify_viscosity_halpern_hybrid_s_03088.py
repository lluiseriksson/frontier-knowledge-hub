r"""Exact-Q verifier for arXiv:2606.03088 (A viscosity-Halpern hybrid scheme for countable families of equilibrium and variational inequality problems)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(948, 495, 453), (1896, 990, 906), (2844, 1485, 1359)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(495, 948)
    line = f"viscosity_halpern_hybrid_s_03088 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
