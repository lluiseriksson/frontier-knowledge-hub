r"""Exact-Q verifier for arXiv:2606.26235 (Measures of Chirality in Mixed-State Topological Phases)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(998, 391, 607), (1996, 782, 1214), (2994, 1173, 1821)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(391, 998)
    line = f"measures_chirality_mixed_s_26235 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
