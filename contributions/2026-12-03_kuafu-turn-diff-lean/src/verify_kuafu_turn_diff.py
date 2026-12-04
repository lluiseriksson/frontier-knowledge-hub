#!/usr/bin/env python3
"""Exact-Q verifier for arXiv:2612.01942 (KuaFu-Credit turn-level differencing)."""
import hashlib
from fractions import Fraction

def main() -> None:
    traj = [Fraction(0, 1), Fraction(3, 10), Fraction(1, 5), Fraction(7, 10), Fraction(11, 10), Fraction(19, 10)]
    diffs = [b - a for a, b in zip(traj, traj[1:])]
    assert sum(diffs) == traj[-1] - traj[0]
    # Reward-penalty decoupling
    rp = sum(d for d in diffs if d > 0)
    rn = sum(-d for d in diffs if d < 0)
    assert rp - rn == traj[-1] - traj[0]
    # Asymmetric weighting alpha=1, beta=3/2 penalizes regressions harder
    net_sym = rp - rn
    net_asym = rp - Fraction(3, 2) * rn
    assert net_asym <= net_sym
    lines = [f"telescope={sum(diffs)} rp={rp} rn={rn} net_asym={net_asym}"]
    digest = hashlib.sha256("\n".join(lines).encode()).hexdigest()[:16]
    print("\n".join(lines))
    print(f"SHA256-16: {digest}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
