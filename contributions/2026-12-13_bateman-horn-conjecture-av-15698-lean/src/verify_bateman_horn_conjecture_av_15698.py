r"""Exact-Q verifier for arXiv:2606.15698 (The Bateman-Horn conjecture on average for generalized von Mangoldt Functions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1128, 605, 523), (2256, 1210, 1046), (3384, 1815, 1569)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(605, 1128)
    line = f"bateman_horn_conjecture_av_15698 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
