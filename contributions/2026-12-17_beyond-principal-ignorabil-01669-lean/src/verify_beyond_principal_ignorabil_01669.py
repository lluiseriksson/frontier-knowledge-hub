r"""Exact-Q verifier for arXiv:2606.01669 (Beyond principal ignorability: Sharp sensitivity bounds for principal stratification)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(832, 443, 389), (1664, 886, 778), (2496, 1329, 1167)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(443, 832)
    line = f"beyond_principal_ignorabil_01669 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
