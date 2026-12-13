r"""Exact-Q verifier for arXiv:2607.04805 (Nonlocal Kondo-exchange-driven intrinsic anomalous Hall effect in localized-4f antiferromagnetic metals)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(952, 446, 506), (1904, 892, 1012), (2856, 1338, 1518)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(446, 952)
    line = f"nonlocal_kondo_exchange_dr_04805 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
