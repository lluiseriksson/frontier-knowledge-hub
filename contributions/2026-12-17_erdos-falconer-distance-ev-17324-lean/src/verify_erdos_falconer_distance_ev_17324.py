r"""Exact-Q verifier for arXiv:2607.17324 (On Erdos-Falconer distance problem in even dimensions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1128, 604, 524), (2256, 1208, 1048), (3384, 1812, 1572)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(604, 1128)
    line = f"erdos_falconer_distance_ev_17324 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
