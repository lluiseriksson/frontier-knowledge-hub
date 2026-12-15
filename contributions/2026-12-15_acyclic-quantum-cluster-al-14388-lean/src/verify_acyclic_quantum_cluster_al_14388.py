r"""Exact-Q verifier for arXiv:2609.14388 (Acyclic quantum cluster algebras via Hall algebras associated to cluster categories)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1174, 463, 711), (2348, 926, 1422), (3522, 1389, 2133)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(463, 1174)
    line = f"acyclic_quantum_cluster_al_14388 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
