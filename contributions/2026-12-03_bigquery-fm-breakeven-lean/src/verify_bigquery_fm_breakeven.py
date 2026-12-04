"""Exact-Q verifier for arXiv:2612.03125 (BigQuery zero-shot FM vs task-specific training breakeven)."""
import hashlib
from fractions import Fraction

def main():
    t_train = 3600000  # 1 hour training in ms
    t_small, t_fm = 2, 12  # ms per query
    breakeven = Fraction(t_train, t_fm - t_small)
    assert breakeven == Fraction(360000, 1)
    for n in [1000, 50000, 359999]:
        assert n * t_fm < t_train + n * t_small
    line = f"t_train_ms={t_train} delta_inf_ms={t_fm - t_small} breakeven_N={breakeven}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
