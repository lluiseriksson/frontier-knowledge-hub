"""Exact rational verifier for wet active-matter force balance & Brinkman-Stokes flows (arXiv:2612.09648)."""
from __future__ import annotations

import hashlib
import json
from fractions import Fraction


def dot(a: list[Fraction], b: list[Fraction]) -> Fraction:
    return sum(x * y for x, y in zip(a, b))


def transverse_proj(q: list[Fraction], f: list[Fraction]) -> list[Fraction]:
    """Exact incompressible Fourier projector P_perp(q) F = F - ((q . F) / |q|^2) * q (flow_eq_fourier)."""
    q_sq = dot(q, q)
    assert q_sq > 0
    coeff = dot(q, f) / q_sq
    return [f[i] - coeff * q[i] for i in range(len(q))]


def main() -> None:
    checks = 0

    # Check 1: Exact three-species Newton third-law & fluid force balance (Fext_balance, swimmer_force_transfer, Ftot_equals_Fext)
    # F_ext + F_{s,o} + F_{f,o} = 0, F_{s,o} = -F_{o,s}, F_{f,o} = -F_{o,f}, F_{o,s} + F_{f,s} = 0
    f_os = [Fraction(3, 2), Fraction(-1, 4), Fraction(2, 5)]
    f_of = [Fraction(-1, 2), Fraction(3, 4), Fraction(1, 5)]
    f_so = [-x for x in f_os]
    f_fo = [-x for x in f_of]
    f_fs = [-x for x in f_os]
    f_sf = [-x for x in f_fs]  # = f_os!
    f_ext = [-(f_so[i] + f_fo[i]) for i in range(3)]
    assert f_sf == f_os
    assert f_ext == [f_os[i] + f_of[i] for i in range(3)]
    f_tot_fl = [f_sf[i] + f_of[i] for i in range(3)]
    assert f_tot_fl == f_ext
    checks += 1

    # Check 2: Incompressible Fourier Brinkman-Stokes Green operator (eta*|q|^2 + gamma)*v + i*q*p = F_ext, q.v = 0
    # Wait over real Fourier modes with real forcing (say sin mode for p, cos mode for v, F), algebraic solve is exact over Q:
    eta = Fraction(2)
    gamma = Fraction(9, 2)
    # Brinkman screening squared nu^2 = eta / gamma = 4/9 => nu = 2/3 (eq:crossnu)
    nu_sq = eta / gamma
    assert nu_sq == Fraction(4, 9)
    # Use integer wavevector q = [1, 2, 2] so |q|^2 = 9:
    q = [Fraction(1), Fraction(2), Fraction(2)]
    q_sq = dot(q, q)
    assert q_sq == Fraction(9)
    pf = transverse_proj(q, f_ext)
    # Projector idempotency P^2 = P and exact incompressibility q . v == 0
    assert transverse_proj(q, pf) == pf
    assert dot(q, pf) == Fraction(0)
    denom = eta * q_sq + gamma  # 2*9 + 9/2 = 45/2
    v = [x / denom for x in pf]
    p_scalar = dot(q, f_ext) / q_sq
    # Verify exact PDE momentum balance: (eta*q^2 + gamma)*v + q*p_scalar == F_ext
    reconstructed = [denom * v[i] + q[i] * p_scalar for i in range(3)]
    assert reconstructed == f_ext
    assert dot(q, v) == Fraction(0)
    checks += 1

    # Check 3: Short-distance viscosity vs long-distance drag crossover at (q*nu)^2 = 1 <=> eta*|q|^2 == gamma
    # At |q_c|^2 = gamma/eta = 9/4:
    qc_sq = gamma / eta
    assert qc_sq * nu_sq == Fraction(1)
    # Viscous regime (|q|^2 > qc^2): eta*|q|^2 > gamma; Drag regime (|q|^2 < qc^2): eta*|q|^2 < gamma
    assert eta * Fraction(4) > gamma > eta * Fraction(1)
    checks += 1

    payload = {
        "paper": "arXiv:2612.09648",
        "checks": checks,
        "nu_sq": str(nu_sq),
        "denom": str(denom),
        "p_scalar": str(p_scalar),
    }
    sha = hashlib.sha256(json.dumps(payload, sort_keys=True).encode("utf-8")).hexdigest()
    print(f"CHECKS={checks}")
    print(f"CERT_SHA256={sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
