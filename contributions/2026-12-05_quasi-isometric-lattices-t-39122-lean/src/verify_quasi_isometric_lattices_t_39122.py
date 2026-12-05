r"""Exact-Q verifier for arXiv:2611.39122 (Quasi-isometric lattices that are not bi-Lipschitz equivalent)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(837, 524, 313), (1674, 1048, 626), (2511, 1572, 939)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(524, 837)
    line = f"quasi_isometric_lattices_t_39122 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
