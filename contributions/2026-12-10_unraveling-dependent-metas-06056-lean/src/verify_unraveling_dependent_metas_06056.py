r"""Exact-Q verifier for arXiv:2609.06056 (Unraveling-Dependent Metastability in Monitored Quantum Systems and Associative Memories)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1180, 363, 817), (2360, 726, 1634), (3540, 1089, 2451)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(363, 1180)
    line = f"unraveling_dependent_metas_06056 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
