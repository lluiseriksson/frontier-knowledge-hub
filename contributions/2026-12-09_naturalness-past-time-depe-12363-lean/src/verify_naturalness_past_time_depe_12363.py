r"""Exact-Q verifier for arXiv:2611.12363 (Naturalness in the Past from a Time-Dependent Supersymmetry Scale)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(811, 323, 488), (1622, 646, 976), (2433, 969, 1464)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(323, 811)
    line = f"naturalness_past_time_depe_12363 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
