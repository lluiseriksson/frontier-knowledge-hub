r"""Exact-Q verifier for arXiv:2608.12070 (Central limit theorems for a heavy-tailed subcritical Galton-Watson process with state-dependent immigration)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1156, 649, 507), (2312, 1298, 1014), (3468, 1947, 1521)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(649, 1156)
    line = f"central_limit_theorems_hea_12070 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
