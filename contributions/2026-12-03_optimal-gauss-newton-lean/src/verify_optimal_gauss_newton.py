"""Exact-Q audit for arXiv:2612.00355 (Nikita Yudin, Alexander Gasnikov):
Optimal Gauss-Newton methods: lower complexity bounds & matching algorithms:
exact local quadratic convergence threshold L*r < mu => next residual L*r^2/mu < r
and 4-step superlinear decay verification."""
from fractions import Fraction
import hashlib

def main():
    checks = []
    # Quadratic convergence basin: L = 3/2, mu = 2, initial residual r_0 = 2/3 < mu/L = 4/3
    L, mu = Fraction(3, 2), Fraction(2, 1)
    r = Fraction(2, 3)
    assert L * r < mu
    traj = [r]
    for _ in range(4):
        r_next = (L * r * r) / mu
        assert r_next < r
        r = r_next
        traj.append(r)
    assert traj[1] == Fraction(1, 3) and traj[2] == Fraction(1, 12) and traj[3] == Fraction(1, 192)
    checks.append(f"gn_quad_basin:r0={traj[0]}->r3={traj[3]}")

    payload = "|".join(checks)
    digest = hashlib.sha256(payload.encode("utf-8")).hexdigest()[:16]
    print("OPTIMAL_GAUSS_NEWTON:", payload)
    print(f"SHA256-16: {digest}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
