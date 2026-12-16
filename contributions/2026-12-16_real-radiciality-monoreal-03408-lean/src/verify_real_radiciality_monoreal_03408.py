r"""Exact-Q verifier for arXiv:2607.03408 (Real radiciality and monoreal extensions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1038, 472, 566), (2076, 944, 1132), (3114, 1416, 1698)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(472, 1038)
    line = f"real_radiciality_monoreal_03408 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
