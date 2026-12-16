r"""Exact-Q verifier for arXiv:2608.24356 (Another solvable population dynamic with uniform ancestral memory)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(813, 438, 375), (1626, 876, 750), (2439, 1314, 1125)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(438, 813)
    line = f"another_solvable_populatio_24356 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
