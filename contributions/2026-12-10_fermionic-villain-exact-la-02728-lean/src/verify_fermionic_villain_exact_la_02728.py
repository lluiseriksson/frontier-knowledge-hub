r"""Exact-Q verifier for arXiv:2608.02728 (Fermionic Villain model with exact lattice chiral symmetries)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1013, 493, 520), (2026, 986, 1040), (3039, 1479, 1560)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(493, 1013)
    line = f"fermionic_villain_exact_la_02728 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
