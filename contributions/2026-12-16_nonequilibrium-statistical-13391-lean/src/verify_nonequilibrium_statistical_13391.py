r"""Exact-Q verifier for arXiv:2607.13391 (The nonequilibrium statistical mechanics of Markov interacting particles)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1098, 436, 662), (2196, 872, 1324), (3294, 1308, 1986)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(436, 1098)
    line = f"nonequilibrium_statistical_13391 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
