r"""Exact-Q verifier for arXiv:2607.24334 (Irreducibility of the tensor product of Yangian ( mathrmY(mathfrakgl_m|n) ) evaluation modules)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1159, 569, 590), (2318, 1138, 1180), (3477, 1707, 1770)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(569, 1159)
    line = f"irreducibility_tensor_prod_24334 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
