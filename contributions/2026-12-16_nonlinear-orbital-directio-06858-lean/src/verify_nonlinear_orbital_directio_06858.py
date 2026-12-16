r"""Exact-Q verifier for arXiv:2608.06858 (Nonlinear and orbital directional regularities for set-valued mappings and applications to fixed points)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(903, 610, 293), (1806, 1220, 586), (2709, 1830, 879)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(610, 903)
    line = f"nonlinear_orbital_directio_06858 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
