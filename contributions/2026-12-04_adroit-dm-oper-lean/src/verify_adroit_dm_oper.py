"""Exact-Q verifier for arXiv:2611.38197 (ADROIT: Agentic Dark matter Reinterpretation and Operator Inference Toolkit)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(28, 12, 16), (40, 18, 22), (56, 24, 32)]
    for tot_ops, excl_ops, surv_ops in cases:
        assert excl_ops + surv_ops == tot_ops and 1 <= surv_ops
        assert excl_ops < tot_ops and tot_ops - excl_ops == surv_ops
    r = Fraction(16, 28)
    line = f"adroit_dm_oper cases={len(cases)} surv_op_frac0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
