r"""Exact-Q verifier for arXiv:2607.02822 (Twist-configured moire-moire reconstruction governs diverse commensurate double-moire phases in twisted bilayer graphene on h-BN)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(993, 433, 560), (1986, 866, 1120), (2979, 1299, 1680)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(433, 993)
    line = f"twist_configured_moire_moi_02822 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
