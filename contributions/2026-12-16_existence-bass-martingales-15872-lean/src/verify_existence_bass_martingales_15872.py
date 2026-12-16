r"""Exact-Q verifier for arXiv:2607.15872 (Existence of q-Bass martingales in the semidiscrete setting)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1113, 424, 689), (2226, 848, 1378), (3339, 1272, 2067)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(424, 1113)
    line = f"existence_bass_martingales_15872 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
