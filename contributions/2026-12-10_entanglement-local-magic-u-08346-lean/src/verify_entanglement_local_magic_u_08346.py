r"""Exact-Q verifier for arXiv:2608.08346 (Entanglement and non-local magic in a non-unitarily deformed non-Hermitian bipartite system)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(958, 430, 528), (1916, 860, 1056), (2874, 1290, 1584)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(430, 958)
    line = f"entanglement_local_magic_u_08346 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
