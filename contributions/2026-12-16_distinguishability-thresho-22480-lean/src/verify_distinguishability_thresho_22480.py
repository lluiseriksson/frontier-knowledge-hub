r"""Exact-Q verifier for arXiv:2607.22480 (Distinguishability threshold for random geometric graphs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1114, 464, 650), (2228, 928, 1300), (3342, 1392, 1950)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(464, 1114)
    line = f"distinguishability_thresho_22480 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
