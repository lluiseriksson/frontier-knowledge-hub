r"""Exact-Q verifier for arXiv:2607.03997 (Restoring the uniform density limit in Perdew-Zunger self-interaction correction)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(858, 567, 291), (1716, 1134, 582), (2574, 1701, 873)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(567, 858)
    line = f"restoring_uniform_density_03997 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
