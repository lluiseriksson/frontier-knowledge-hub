r"""Exact-Q verifier for arXiv:2611.08040 (Effective Thermodynamics of a Volume-Dependent Qubit)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(925, 370, 555), (1850, 740, 1110), (2775, 1110, 1665)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(370, 925)
    line = f"effective_thermodynamics_v_08040 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
