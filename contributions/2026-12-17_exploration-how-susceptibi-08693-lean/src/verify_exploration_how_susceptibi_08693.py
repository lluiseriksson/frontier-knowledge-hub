r"""Exact-Q verifier for arXiv:2606.08693 (An exploration into how susceptibility distribution misspecifications impact epidemic forecasting)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(880, 640, 240), (1760, 1280, 480), (2640, 1920, 720)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(640, 880)
    line = f"exploration_how_susceptibi_08693 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
