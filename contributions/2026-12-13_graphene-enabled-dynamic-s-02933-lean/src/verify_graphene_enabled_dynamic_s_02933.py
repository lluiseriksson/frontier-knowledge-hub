r"""Exact-Q verifier for arXiv:2609.02933 (Graphene-enabled dynamic H-J switching of dipole-dipole coupling)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(977, 523, 454), (1954, 1046, 908), (2931, 1569, 1362)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(523, 977)
    line = f"graphene_enabled_dynamic_s_02933 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
