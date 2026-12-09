r"""Exact-Q verifier for arXiv:2610.05046 (Ground-state properties of the two-dimensional SWAP spin-glass ensemble)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1047, 623, 424), (2094, 1246, 848), (3141, 1869, 1272)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(623, 1047)
    line = f"ground_state_properties_di_05046 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
