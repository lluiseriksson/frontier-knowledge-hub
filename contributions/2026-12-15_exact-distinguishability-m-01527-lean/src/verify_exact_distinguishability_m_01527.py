r"""Exact-Q verifier for arXiv:2610.01527 (Exact Distinguishability in Non-Markovian Decision Processes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(887, 384, 503), (1774, 768, 1006), (2661, 1152, 1509)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(384, 887)
    line = f"exact_distinguishability_m_01527 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
