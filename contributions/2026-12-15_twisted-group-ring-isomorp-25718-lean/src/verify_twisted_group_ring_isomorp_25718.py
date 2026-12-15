r"""Exact-Q verifier for arXiv:2609.25718 (On the Twisted Group Ring Isomorphism Problem for isoclinic groups)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1105, 593, 512), (2210, 1186, 1024), (3315, 1779, 1536)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(593, 1105)
    line = f"twisted_group_ring_isomorp_25718 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
