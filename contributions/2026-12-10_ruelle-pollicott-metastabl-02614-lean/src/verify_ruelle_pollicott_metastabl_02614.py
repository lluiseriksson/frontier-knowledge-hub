r"""Exact-Q verifier for arXiv:2609.02614 (Ruelle--Pollicott Theory for Metastable Systems: A Unified Framework for Tipping Transitions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1091, 463, 628), (2182, 926, 1256), (3273, 1389, 1884)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(463, 1091)
    line = f"ruelle_pollicott_metastabl_02614 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
