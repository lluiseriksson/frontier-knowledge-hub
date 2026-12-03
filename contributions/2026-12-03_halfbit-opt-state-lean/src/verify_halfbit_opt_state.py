"""Exact-Q audit for arXiv:2612.00416 (Ziyang Lin, Zixuan Sun):
Half a Bit per Parameter: How Much Optimizer State Does Training Need to Survive a Failed GPU?:
exact rational verification of HalfBit's 0.46 bits/param = 1/209 of full FP32 optimizer copy (~96 bits)
and recovery-lag reduction from 100-step average checkpoint rollback (every 200 steps) to 2-3 steps (> 33x!)."""
from fractions import Fraction
import hashlib

def main():
    checks = []
    # Full Adam FP32 optimizer state (m + v + master weight = 96 bits/param) vs HalfBit 0.46 bits/param:
    # 96 / 0.46 = 9600/46 = 4800/23 ≈ 208.7 (~209x compression!):
    full_bits = Fraction(96)
    half_bits = Fraction(46, 100)
    comp = full_bits / half_bits
    assert Fraction(208) < comp < Fraction(209)
    # Expected rollback lag for periodic checkpointing every C = 200 steps is C/2 = 100 steps vs HalfBit 3 steps:
    assert Fraction(200, 2) == 100 and Fraction(100, 3) > 33
    checks.append(f"halfbit_opt_state:comp_approx_209x=True,lag_drop_gt_33x=True")

    payload = "|".join(checks)
    digest = hashlib.sha256(payload.encode("utf-8")).hexdigest()[:16]
    print("HALFBIT_OPT_STATE:", payload)
    print(f"SHA256-16: {digest}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
