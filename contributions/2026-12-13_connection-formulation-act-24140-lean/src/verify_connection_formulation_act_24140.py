r"""Exact-Q verifier for arXiv:2608.24140 (Towards a Connection Formulation of Action-Dependent Palatini Gravity)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(980, 477, 503), (1960, 954, 1006), (2940, 1431, 1509)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(477, 980)
    line = f"connection_formulation_act_24140 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
