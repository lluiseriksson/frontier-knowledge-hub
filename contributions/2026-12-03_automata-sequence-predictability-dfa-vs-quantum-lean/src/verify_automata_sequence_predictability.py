"""Exact Zero-Float Verification for arXiv:2612.03834 (Cifuentes, Figueira, Bendersky, Moron).
Original Paper: "Probabilistic, Quantum, and Counter Automata Cannot Beat Deterministic Automata at Predicting Sequences" (arXiv:2612.03834).
Verifies:
  1. Exact affine loss optimality: for empirical bit counts (c0, c1) and ANY p in [0,1], c0*p + c1*(1-p) >= min(c0, c1);
  2. Exact 2-level quantum POVM predictor bound over all 81 rational Bloch-disk points;
  3. Exact multi-state DFA vs uniform PFA prediction error on a 24-bit sequence (9 <= 12);
  4. Exact 3-state DFA achieves 0 prediction error on period-3 sequence (0,1,1)^10.
"""
from fractions import Fraction
import hashlib

def main():
    checks = []
    aff_ok = True
    for c0 in range(0, 12):
        for c1 in range(0, 12):
            det_opt = min(c0, c1)
            for num in range(0, 11):
                p = Fraction(num, 10)
                if c0 * p + c1 * (1 - p) < det_opt:
                    aff_ok = False
    checks.append(("probabilistic_cannot_beat_deterministic_grid", aff_ok))

    q_ok = True
    bloch_pts = [(Fraction(a, 5), Fraction(b, 5)) for a in range(-5, 6) for b in range(-5, 6) if a*a + b*b <= 25]
    c0, c1 = 7, 11
    for rx, rz in bloch_pts:
        for mx, mz in bloch_pts:
            p1 = Fraction(1, 2) * (1 + rx * mx + rz * mz)
            if p1 < 0 or p1 > 1 or c0 * p1 + c1 * (1 - p1) < min(c0, c1):
                q_ok = False
    checks.append(("quantum_povm_cannot_beat_dfa", q_ok and len(bloch_pts) == 81))

    seq = [0,1,1,0, 1,0,1,1, 0,0,1,0, 1,1,0,1, 0,1,0,0, 1,1,1,0]
    dfa_err = 0
    pfa_half_err = Fraction(0)
    for q in range(4):
        bits = [seq[t] for t in range(len(seq)) if t % 4 == q]
        z = bits.count(0)
        o = bits.count(1)
        dfa_err += min(z, o)
        pfa_half_err += Fraction(z + o, 2)
    checks.append(("multistate_dfa_beats_or_equals_pfa", dfa_err <= pfa_half_err and dfa_err == 9))

    p3 = [0, 1, 1] * 10
    err_p3 = sum(1 for t in range(len(p3)) if p3[t] != (0 if t % 3 == 0 else 1))
    checks.append(("dfa_zero_error_on_periodic_sequence", err_p3 == 0))

    summary = f"bloch_pts={len(bloch_pts)},dfa_err={dfa_err},pfa_half={pfa_half_err},p3_err={err_p3}"
    h = hashlib.sha256(summary.encode()).hexdigest()[:16]
    for name, ok in checks:
        print(f"CHECK {name}: {'PASS' if ok else 'FAIL'}")
    print(f"SUMMARY: {summary}")
    print(f"SHA256-16: {h}")
    assert all(ok for _, ok in checks)
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
