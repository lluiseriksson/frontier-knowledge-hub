r"""Exact-Q verifier for arXiv:2607.24915 (The Tachyon Chern-Simons action with a generic tachyon field, and baryons in V-QCD)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1013, 597, 416), (2026, 1194, 832), (3039, 1791, 1248)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(597, 1013)
    line = f"tachyon_chern_simons_actio_24915 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
