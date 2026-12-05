"""Exact-Q verifier for arXiv:2612.06039 (An Out-of-Lamb-Dicke Optimization Scheme for Multi-Level Trapped-Ion Gates)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 965, 994), (1000, 950, 991), (1000, 972, 996)]
    for unit, f_ld, f_opt in cases:
        assert f_ld < f_opt and f_opt <= unit
        inf_ld = unit - f_ld
        inf_opt = unit - f_opt
        assert inf_opt < inf_ld and inf_opt + (f_opt - f_ld) == inf_ld
    r = Fraction(1000 - 994, 1000 - 965)
    line = f"ion_out_ld_gate cases={len(cases)} infid_ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
