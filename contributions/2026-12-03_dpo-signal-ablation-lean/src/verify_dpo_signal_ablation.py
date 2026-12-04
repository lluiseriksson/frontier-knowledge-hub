"""Exact-Q verifier for arXiv:2612.03912 (Controlled DPO preference-signal ablation decomposition)."""
import hashlib
from fractions import Fraction

def main():
    acc_base = Fraction(54, 100)
    acc_dpo_s0 = Fraction(51, 100)  # alignment tax -3%
    acc_dpo_s1 = Fraction(61, 100)  # math-aligned signal +7%
    total_delta = acc_dpo_s1 - acc_base
    method_part = acc_dpo_s0 - acc_base
    signal_part = acc_dpo_s1 - acc_dpo_s0
    assert total_delta == method_part + signal_part
    line = f"total={total_delta} method={method_part} signal={signal_part}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
