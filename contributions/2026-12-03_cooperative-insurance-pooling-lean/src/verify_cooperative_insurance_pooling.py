"""Exact-Q verifier for cooperative insurance pooling default subadditivity & limited-liability decomposition (arXiv:2612.02801)."""
from fractions import Fraction
import hashlib

def main():
    lines = []
    ok = True

    # 1. Limited-liability claim decomposition: min(X, A) + max(X - A, 0) == X
    # and pooling default subadditivity: max((X+Y) - (A1+A2), 0) <= max(X - A1, 0) + max(Y - A2, 0)
    grid_ok = True
    strict_gain = False
    for X in [Fraction(2), Fraction(7), Fraction(10), Fraction(15)]:
        for Y in [Fraction(1), Fraction(2), Fraction(6), Fraction(12)]:
            for A1, A2 in [(Fraction(7), Fraction(6)), (Fraction(10), Fraction(5))]:
                paid1, def1 = min(X, A1), max(X - A1, Fraction(0))
                paid2, def2 = min(Y, A2), max(Y - A2, Fraction(0))
                def_pool = max((X + Y) - (A1 + A2), Fraction(0))
                if paid1 + def1 != X or paid2 + def2 != Y or def_pool > def1 + def2:
                    grid_ok = False
                if def_pool < def1 + def2:
                    strict_gain = True
    ok &= (grid_ok and strict_gain)
    lines.append(f"cooperative_pooling_32cases: decomp_and_subadd={grid_ok} strict_diversification_gain={strict_gain}")

    # 2. Explicit cooperative solvency rescue: (X=10, A1=7) defaults by 3; (Y=2, A2=6) has surplus 4 -> pooled default = 0!
    d1 = max(Fraction(10) - Fraction(7), Fraction(0))
    d2 = max(Fraction(2) - Fraction(6), Fraction(0))
    dp = max(Fraction(12) - Fraction(13), Fraction(0))
    rescue_ok = (d1 == 3 and d2 == 0 and dp == 0 and dp < d1 + d2)
    ok &= rescue_ok
    lines.append(f"solvency_rescue: standalone_def=({d1},{d2}) pooled_def={dp} ok={rescue_ok}")

    # 3. Coherent risk translation invariance on worst-case shortfall: max(X + c - (A + c), 0) == max(X - A, 0)
    tr_ok = all(max((Fraction(10) + c) - (Fraction(7) + c), Fraction(0)) == Fraction(3)
                for c in [Fraction(-5), Fraction(0), Fraction(3, 2), Fraction(100)])
    ok &= tr_ok
    lines.append(f"capital_translation_invariance={tr_ok}")

    payload = "\n".join(lines)
    digest = hashlib.sha256(payload.encode()).hexdigest()[:16]
    print(payload)
    print(f"SHA256-16: {digest}")
    print("OVERALL:", "ALL PASS" if ok else "FAIL")
    assert ok

if __name__ == "__main__":
    main()
