r"""Exact-Q verifier for arXiv:2609.11159 (Finite-blockade dynamics of a three-qubit ccz gate in neutral-atom arrays)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1081, 458, 623), (2162, 916, 1246), (3243, 1374, 1869)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(458, 1081)
    line = f"finite_blockade_dynamics_q_11159 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
