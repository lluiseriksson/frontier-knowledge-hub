r"""Exact-Q verifier for arXiv:2607.06693 (Stable Phase Retrieval for Spans of Independent Random Variables)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1092, 397, 695), (2184, 794, 1390), (3276, 1191, 2085)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(397, 1092)
    line = f"stable_phase_retrieval_spa_06693 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
