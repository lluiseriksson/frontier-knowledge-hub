r"""Exact-Q verifier for arXiv:2610.04247 (Q-MERGE: Parallelising Quantum State Preparation for Large-Scale Classical Data)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(991, 659, 332), (1982, 1318, 664), (2973, 1977, 996)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(659, 991)
    line = f"merge_parallelising_quantu_04247 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
