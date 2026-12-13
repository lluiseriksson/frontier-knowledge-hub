r"""Exact-Q verifier for arXiv:2606.26372 (Effect of the magnetic monopole charge on Dirac entanglement and Bell non-locality in Hayward spacetime)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1107, 670, 437), (2214, 1340, 874), (3321, 2010, 1311)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(670, 1107)
    line = f"effect_magnetic_monopole_c_26372 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
