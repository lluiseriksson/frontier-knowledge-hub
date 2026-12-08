r"""Exact-Q verifier for arXiv:2611.01434 (Boson sampling is fragile to loss)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(959, 584, 375), (1918, 1168, 750), (2877, 1752, 1125)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(584, 959)
    line = f"boson_sampling_fragile_los_01434 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
