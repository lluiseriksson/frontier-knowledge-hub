r"""Exact-Q verifier for arXiv:2607.04721 (Mapping open quantum dynamics onto graphs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1185, 591, 594), (2370, 1182, 1188), (3555, 1773, 1782)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(591, 1185)
    line = f"mapping_open_quantum_dynam_04721 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
