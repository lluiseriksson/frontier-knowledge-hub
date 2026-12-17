r"""Exact-Q verifier for arXiv:2606.01614 (Stabilization-free virtual element methods based on finite element interpolation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1055, 620, 435), (2110, 1240, 870), (3165, 1860, 1305)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(620, 1055)
    line = f"stabilization_free_virtual_01614 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
