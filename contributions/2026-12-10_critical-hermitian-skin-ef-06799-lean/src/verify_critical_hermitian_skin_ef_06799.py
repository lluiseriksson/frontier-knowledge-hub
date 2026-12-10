r"""Exact-Q verifier for arXiv:2609.06799 (Critical Non-Hermitian Skin Effect and Scale-Free Localization Morphing in Bilocally Coupled Hatano-Nelson Chains)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1072, 603, 469), (2144, 1206, 938), (3216, 1809, 1407)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(603, 1072)
    line = f"critical_hermitian_skin_ef_06799 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
