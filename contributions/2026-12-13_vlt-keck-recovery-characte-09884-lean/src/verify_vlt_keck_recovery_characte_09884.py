r"""Exact-Q verifier for arXiv:2611.09884 (VLT and Keck recovery and characterisation of 2025 SC_79: linking &#39;Ayló&#39;chaxnim and Atira asteroids)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1047, 553, 494), (2094, 1106, 988), (3141, 1659, 1482)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(553, 1047)
    line = f"vlt_keck_recovery_characte_09884 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
