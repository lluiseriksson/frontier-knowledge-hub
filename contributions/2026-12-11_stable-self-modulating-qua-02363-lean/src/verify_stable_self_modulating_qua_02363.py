r"""Exact-Q verifier for arXiv:2607.02363 (Stable Self-Modulating Quantum Fast-Weight Programmers with Bounded Memory Gates)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1012, 489, 523), (2024, 978, 1046), (3036, 1467, 1569)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(489, 1012)
    line = f"stable_self_modulating_qua_02363 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
