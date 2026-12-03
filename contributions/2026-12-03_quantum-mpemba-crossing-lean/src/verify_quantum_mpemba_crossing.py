"""Exact-Q verifier for strong quantum Mpemba effect 2-mode spectral crossing (arXiv:2612.03770)."""
from fractions import Fraction
import hashlib

def main():
    lines = []
    ok = True

    # 1. Exact 2-mode discrete relaxation with slow eigenvalue r1 = 3/4 and fast eigenvalue r2 = 1/4:
    # "Cold" state starts closer: d_cold(t) = 1 * (3/4)^t + 0 * (1/4)^t (distance 1 at t=0)
    # "Hot" strong-Mpemba state (zero overlap with slow mode): d_hot(t) = 0 * (3/4)^t + 4 * (1/4)^t (distance 4 > 1 at t=0!)
    # Crossing: at t=0: 4 > 1; at t=1: 1 > 3/4; at t=2: 4/16 = 1/4 < 9/16 (HOT OVERTAKES COLD!)
    r1, r2 = Fraction(3, 4), Fraction(1, 4)
    d_cold = [r1 ** t for t in range(6)]
    d_hot = [4 * (r2 ** t) for t in range(6)]
    # Check initial ordering d_hot(0) > d_cold(0), crossing at t = 2, and strict dominance d_hot(t) < d_cold(t) for ALL t >= 2!
    cross_ok = (d_hot[0] > d_cold[0] and d_hot[1] > d_cold[1] and
                all(d_hot[t] < d_cold[t] for t in range(2, 6)))
    ok &= cross_ok
    lines.append(f"strong_mpemba_crossing: t0=({d_hot[0]}>{d_cold[0]}) t2=({d_hot[2]}<{d_cold[2]}) all_t_ge_2={cross_ok}")

    # 2. Exact exponential separation ratio d_hot(t) / d_cold(t) = 4 * (r2 / r1)^t = 4 * (1/3)^t -> 0 monotonically!
    ratios = [d_hot[t] / d_cold[t] for t in range(6)]
    rat_ok = all(ratios[t] == 4 * (Fraction(1, 3) ** t) for t in range(6)) and ratios[2] == Fraction(4, 9) < 1
    ok &= rat_ok
    lines.append(f"mpemba_ratio_decay={[str(x) for x in ratios]} ok={rat_ok}")

    payload = "\n".join(lines)
    digest = hashlib.sha256(payload.encode()).hexdigest()[:16]
    print(payload)
    print(f"SHA256-16: {digest}")
    print("OVERALL:", "ALL PASS" if ok else "FAIL")
    assert ok

if __name__ == "__main__":
    main()
