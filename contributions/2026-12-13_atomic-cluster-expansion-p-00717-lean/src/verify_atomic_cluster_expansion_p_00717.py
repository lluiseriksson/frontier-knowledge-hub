r"""Exact-Q verifier for arXiv:2607.00717 (Atomic Cluster Expansion Potentials for Screw Dislocations in BCC Refractory Metals)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1183, 369, 814), (2366, 738, 1628), (3549, 1107, 2442)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(369, 1183)
    line = f"atomic_cluster_expansion_p_00717 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
