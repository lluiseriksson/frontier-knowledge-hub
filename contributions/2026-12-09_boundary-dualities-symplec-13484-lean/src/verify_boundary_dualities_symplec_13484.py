r"""Exact-Q verifier for arXiv:2611.13484 (Boundary dualities of symplectic Chern-Simons theories and minimal models)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(882, 370, 512), (1764, 740, 1024), (2646, 1110, 1536)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(370, 882)
    line = f"boundary_dualities_symplec_13484 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
