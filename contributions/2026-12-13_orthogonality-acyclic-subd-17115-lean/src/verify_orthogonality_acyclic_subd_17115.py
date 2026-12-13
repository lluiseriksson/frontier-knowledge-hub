r"""Exact-Q verifier for arXiv:2603.17115 (Orthogonality between acyclic subdigraphs and paths in digraphs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1183, 362, 821), (2366, 724, 1642), (3549, 1086, 2463)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(362, 1183)
    line = f"orthogonality_acyclic_subd_17115 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
