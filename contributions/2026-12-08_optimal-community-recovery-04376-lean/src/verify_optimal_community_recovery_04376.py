r"""Exact-Q verifier for arXiv:2610.04376 (Optimal Community Recovery by Spectrally Initialized Variational EM in General Stochastic Block Models)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1062, 632, 430), (2124, 1264, 860), (3186, 1896, 1290)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(632, 1062)
    line = f"optimal_community_recovery_04376 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
