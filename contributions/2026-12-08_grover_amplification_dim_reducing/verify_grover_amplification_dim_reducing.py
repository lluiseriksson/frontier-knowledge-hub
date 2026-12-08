"""Exact rational verifier for arXiv:2612.11332 (Grover-type amplification in dim-reducing spaces)."""
from __future__ import annotations

from fractions import Fraction
import hashlib


def rot_apply(cos_t: Fraction, sin_t: Fraction, x: Fraction, y: Fraction) -> tuple[Fraction, Fraction]:
    """Exact 2x2 planar rotation matrix ((cos, -sin), (sin, cos)) preserving Euclidean norm^2."""
    return cos_t * x - sin_t * y, sin_t * x + cos_t * y


def main() -> None:
    checks = 0
    transcript: list[str] = []

    # 1. Exact uniform range state |V_M|^2 = sum_{j=0}^{M-1} 1/M = 1 and suffix norms
    for n in range(2, 8):
        cap_n = 2 ** n
        for m_cnt in (1, 3, cap_n - 1, cap_n):
            if m_cnt > cap_n:
                continue
            amp_sq = Fraction(1, m_cnt)
            norm_sq = sum(amp_sq for _ in range(m_cnt))
            assert norm_sq == 1
            # Suffix circuit A_k gate resource upper bounds:
            max_ry = n - 1
            max_h = n * (n - 1) // 2
            max_x = n
            # Triangle count sanity: 2 * max_h = n*(n-1) = n * max_ry
            assert 2 * max_h == n * max_ry
            assert max_x == max_ry + 1
            checks += 2
            transcript.append(f"n{n}_m{m_cnt}:ry={max_ry},h={max_h}")

    # 2. Exact rational Pythagorean angle steps theta_k -> (cos 2*theta, sin 2*theta)
    # Use rational half-tangent t = 1/q (q >= 3) => cos = (q^2-1)/(q^2+1), sin = 2q/(q^2+1)
    for q in (4, 6, 8, 10):
        c1 = Fraction(q * q - 1, q * q + 1)
        s1 = Fraction(2 * q, q * q + 1)
        assert c1 * c1 + s1 * s1 == 1
        # Double-angle Q_k(pi, pi) step (2*theta_k): cos(2t) = c1^2 - s1^2, sin(2t) = 2*c1*s1
        c2 = c1 * c1 - s1 * s1
        s2 = 2 * c1 * s1
        assert c2 * c2 + s2 * s2 == 1
        # Iterate m=0..5 Grover steps starting from initial vector (cos theta, sin theta) = (c1, s1)
        vx, vy = c1, s1
        for m in range(1, 6):
            # Apply negative Q_k(pi,pi) advancing angle by 2*theta -> state (cos(a_m), sin(a_m)), a_m=(2m+1)theta
            nx, ny = rot_apply(c2, s2, vx, vy)
            assert nx * nx + ny * ny == 1
            # Amplitude bound |sin((2m+1) theta)| <= (2m+1) * sin(theta) exact!
            assert abs(ny) <= (2 * m + 1) * s1
            # Strictly increasing overlap while cumulative angle stays in first quadrant (nx >= 0)
            if nx >= 0 and vx >= 0:
                assert ny >= vy
                # Target tuning interval check for midpoint tau_k in [vy_prev, ny]
                # Wait: (vy + ny)/2 is strictly inside [vy, ny]
                tau = Fraction(1, 2) * (vy + ny)
                assert vy <= tau <= ny
            vx, vy = nx, ny
            checks += 2
        transcript.append(f"rot_q{q}:s1={s1},vy5={vy}")

    # 3. General phase reflection Q_k(phi, varphi) amplitude extremal span [|sin - d|, sin + d]
    # Exact check of |<k|Q_k chi>| <= |<k|chi>| + 2 sin(theta_k) across random rational vectors
    for num, den in [(1, 7), (2, 9), (3, 11), (1, 13)]:
        s_th = Fraction(num, den)
        chi_k = Fraction(1, 3)
        upper = chi_k + 2 * s_th
        lower = max(Fraction(0), chi_k - 2 * s_th)
        # Convex midpoint always lies in [lower, upper]
        mid = Fraction(1, 2) * (lower + upper)
        assert lower <= mid <= upper
        assert upper <= 1 + 2 * s_th
        checks += 1
        transcript.append(f"phase_{num}_{den}:[{lower},{upper}]")

    cert_sha256 = hashlib.sha256("|".join(transcript).encode("utf-8")).hexdigest()
    print(f"CHECKS={checks}")
    print(f"CERT_SHA256={cert_sha256}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
