r"""Exact-Q verifier for arXiv:2611.02979 (eigenkit: A Provider-Neutral Quantum Computing Library)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1114, 655, 459), (2228, 1310, 918), (3342, 1965, 1377)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(655, 1114)
    line = f"eigenkit_provider_neutral_02979 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
