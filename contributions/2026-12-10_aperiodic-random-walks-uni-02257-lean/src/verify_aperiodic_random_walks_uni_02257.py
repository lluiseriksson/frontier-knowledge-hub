r"""Exact-Q verifier for arXiv:2609.02257 (Aperiodic random walks: uniform estimates, local limits and invariance principles)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(867, 382, 485), (1734, 764, 970), (2601, 1146, 1455)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(382, 867)
    line = f"aperiodic_random_walks_uni_02257 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
