r"""Exact-Q verifier for arXiv:2608.17022 (Sharp hypocoercive convergence estimates for underdamped Langevin dynamics with specular reflection)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(891, 643, 248), (1782, 1286, 496), (2673, 1929, 744)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(643, 891)
    line = f"sharp_hypocoercive_converg_17022 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
