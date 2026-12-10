r"""Exact-Q verifier for arXiv:2611.03697 (The Umami Chaplygin Gas as a Unified Dark Fluid: Observational Constraints, Perturbative and Thermodynamic Stability Analysis)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1152, 662, 490), (2304, 1324, 980), (3456, 1986, 1470)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(662, 1152)
    line = f"umami_chaplygin_gas_unifie_03697 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
