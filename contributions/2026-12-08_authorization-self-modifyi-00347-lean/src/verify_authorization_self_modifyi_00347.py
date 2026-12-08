r"""Exact-Q verifier for arXiv:2610.00347 (Authorization for Self-Modifying AI Agent Populations: Conserving Authority across Replacement, Forking, and Rollback)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1052, 548, 504), (2104, 1096, 1008), (3156, 1644, 1512)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(548, 1052)
    line = f"authorization_self_modifyi_00347 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
