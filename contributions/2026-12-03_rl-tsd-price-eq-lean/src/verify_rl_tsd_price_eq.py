"""Exact-Q verifier for arXiv:2612.04323 (RL Trait Selection Decomposition Price equation)."""
import hashlib
from fractions import Fraction

def main():
    # Binary trait prevalence p=1/4, rewards r_trait=3, r_notrait=1
    p = Fraction(1, 4)
    r1, r0 = Fraction(3, 1), Fraction(1, 1)
    rbar = p * r1 + (1 - p) * r0
    p_after = (p * r1) / rbar
    delta_sel = p_after - p
    assert delta_sel == p * (1 - p) * (r1 - r0) / rbar
    assert delta_sel > 0
    line = f"p={p} p_after={p_after} delta_sel={delta_sel}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
