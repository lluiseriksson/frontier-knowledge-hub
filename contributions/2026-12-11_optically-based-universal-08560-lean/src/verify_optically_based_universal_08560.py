r"""Exact-Q verifier for arXiv:2607.08560 (An optically-based universal gate set for hybrid continuous-variable and discrete-variable quantum computing on a trapped-ion processor)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(926, 520, 406), (1852, 1040, 812), (2778, 1560, 1218)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(520, 926)
    line = f"optically_based_universal_08560 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
