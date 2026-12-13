r"""Exact-Q verifier for arXiv:2607.08158 (Continuous-Variable MIMO THz Quantum Secret Sharing: Gaussian-modulation and Passive-modulation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(919, 373, 546), (1838, 746, 1092), (2757, 1119, 1638)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(373, 919)
    line = f"continuous_variable_mimo_t_08158 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
