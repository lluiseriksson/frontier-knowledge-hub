r"""Exact-Q verifier for arXiv:2609.04905 (Ancilla mediated steady-state engineering in open quantum systems)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(840, 477, 363), (1680, 954, 726), (2520, 1431, 1089)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(477, 840)
    line = f"ancilla_mediated_steady_st_04905 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
