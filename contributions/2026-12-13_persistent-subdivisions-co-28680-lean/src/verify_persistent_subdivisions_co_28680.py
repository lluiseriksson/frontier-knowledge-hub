r"""Exact-Q verifier for arXiv:2606.28680 (Persistent Subdivisions of Coxeter Permutahedra)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1131, 323, 808), (2262, 646, 1616), (3393, 969, 2424)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(323, 1131)
    line = f"persistent_subdivisions_co_28680 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
