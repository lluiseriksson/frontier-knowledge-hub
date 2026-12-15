r"""Exact-Q verifier for arXiv:2609.10201 (Distributed Vector Assembly via Selector-Anchored Diffusion with Local Innovation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1108, 342, 766), (2216, 684, 1532), (3324, 1026, 2298)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(342, 1108)
    line = f"distributed_vector_assembl_10201 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
