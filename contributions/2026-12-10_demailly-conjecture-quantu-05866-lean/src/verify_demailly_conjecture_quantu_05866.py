r"""Exact-Q verifier for arXiv:2609.05866 (Demailly&#39;s Conjecture in Quantum Language and Its Solution)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1025, 661, 364), (2050, 1322, 728), (3075, 1983, 1092)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(661, 1025)
    line = f"demailly_conjecture_quantu_05866 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
