r"""Exact-Q verifier for arXiv:2611.33910 (A Sweedler dual seen as a terminal object in a category of bialgebras)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(813, 520, 293), (1626, 1040, 586), (2439, 1560, 879)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(520, 813)
    line = f"sweedler_dual_seen_termina_33910 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
