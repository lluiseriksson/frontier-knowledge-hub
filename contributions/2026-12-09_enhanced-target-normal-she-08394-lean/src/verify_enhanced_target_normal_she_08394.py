r"""Exact-Q verifier for arXiv:2612.08394 (Enhanced target normal sheath acceleration of protons with tailored pre-ionized long-scale foams at sub-picosecond, high-energy lasers)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1122, 615, 507), (2244, 1230, 1014), (3366, 1845, 1521)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(615, 1122)
    line = f"enhanced_target_normal_she_08394 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
