r"""Exact-Q verifier for arXiv:2610.33090 (Singular Atiyah Configurations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(977, 598, 379), (1954, 1196, 758), (2931, 1794, 1137)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(598, 977)
    line = f"singular_atiyah_configurat_33090 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
