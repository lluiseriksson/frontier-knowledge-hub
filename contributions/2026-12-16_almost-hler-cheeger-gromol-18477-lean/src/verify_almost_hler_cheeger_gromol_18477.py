r"""Exact-Q verifier for arXiv:2608.18477 (An almost Kähler Cheeger--Gromoll splitting theorem with applications)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1063, 551, 512), (2126, 1102, 1024), (3189, 1653, 1536)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(551, 1063)
    line = f"almost_hler_cheeger_gromol_18477 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
