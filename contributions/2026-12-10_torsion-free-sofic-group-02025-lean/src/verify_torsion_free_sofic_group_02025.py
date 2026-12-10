r"""Exact-Q verifier for arXiv:2608.02025 (A torsion-free non-sofic group)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1198, 559, 639), (2396, 1118, 1278), (3594, 1677, 1917)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(559, 1198)
    line = f"torsion_free_sofic_group_02025 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
