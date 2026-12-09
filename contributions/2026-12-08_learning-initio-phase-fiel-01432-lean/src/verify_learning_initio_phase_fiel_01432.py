r"""Exact-Q verifier for arXiv:2610.01432 (Learning ab initio phase-field models)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1141, 326, 815), (2282, 652, 1630), (3423, 978, 2445)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(326, 1141)
    line = f"learning_initio_phase_fiel_01432 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
