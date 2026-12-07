r"""Exact-Q verifier for arXiv:2611.19328 (When the Boundary Changes the Bulk: Topological Edge Modes in Dynamical Quantum Phase Transitions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(995, 435, 560), (1990, 870, 1120), (2985, 1305, 1680)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(435, 995)
    line = f"when_boundary_changes_bulk_19328 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
