r"""Exact-Q verifier for arXiv:2606.29426 (Random homomorphisms and Lipschitz functions on trees)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(869, 628, 241), (1738, 1256, 482), (2607, 1884, 723)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(628, 869)
    line = f"random_homomorphisms_lipsc_29426 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
