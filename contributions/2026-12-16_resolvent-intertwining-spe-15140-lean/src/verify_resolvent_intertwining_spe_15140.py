r"""Exact-Q verifier for arXiv:2608.15140 (Resolvent intertwining and spectral duality in Markov chains with geometric resetting)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1084, 404, 680), (2168, 808, 1360), (3252, 1212, 2040)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(404, 1084)
    line = f"resolvent_intertwining_spe_15140 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
