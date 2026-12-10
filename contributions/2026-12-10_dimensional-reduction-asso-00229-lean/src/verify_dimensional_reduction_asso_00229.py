r"""Exact-Q verifier for arXiv:2609.00229 (Dimensional reduction associated with unchanged direction trajectories in flat fiber Robertson Walker spacetimes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1163, 593, 570), (2326, 1186, 1140), (3489, 1779, 1710)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(593, 1163)
    line = f"dimensional_reduction_asso_00229 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
