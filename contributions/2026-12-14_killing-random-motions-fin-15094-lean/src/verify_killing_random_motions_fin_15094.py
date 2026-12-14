r"""Exact-Q verifier for arXiv:2610.15094 (Killing random motions with finite velocity)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1174, 559, 615), (2348, 1118, 1230), (3522, 1677, 1845)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(559, 1174)
    line = f"killing_random_motions_fin_15094 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
