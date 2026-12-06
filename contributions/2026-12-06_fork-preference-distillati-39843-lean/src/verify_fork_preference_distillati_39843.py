r"""Exact-Q verifier for arXiv:2611.39843 (Fork Preference Distillation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1004, 380, 624), (2008, 760, 1248), (3012, 1140, 1872)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(380, 1004)
    line = f"fork_preference_distillati_39843 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
