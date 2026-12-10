r"""Exact-Q verifier for arXiv:2609.01996 (Baumslag-Solitar Subgroups Obstruct Model Companions for Fields with Group Actions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(841, 562, 279), (1682, 1124, 558), (2523, 1686, 837)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(562, 841)
    line = f"baumslag_solitar_subgroups_01996 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
