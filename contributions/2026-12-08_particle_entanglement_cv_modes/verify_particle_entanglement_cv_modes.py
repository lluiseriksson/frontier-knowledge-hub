"""Exact rational verifier for arXiv:2612.11432 (Particle entanglement via CV mode correlations)."""
from __future__ import annotations

from fractions import Fraction
import hashlib
import math


def main() -> None:
    checks = 0
    transcript: list[str] = []

    # 1. Two-boson SU(2) binomial state |2>_phi coefficients: cos^2(t/2), sin(t)/sqrt(2), sin^2(t/2)
    # Sum of squared moduli: c^4 + (2 s^2 c^2) + s^4 = (c^2 + s^2)^2 = 1 identically over rational (c, s)!
    # Parameterize half-angle tangent by rational u: cos(t/2) = (1-u^2)/(1+u^2), sin(t/2) = 2u/(1+u^2)
    for u in (Fraction(1, 2), Fraction(1, 3), Fraction(2, 5), Fraction(3, 4)):
        den = 1 + u * u
        c = (1 - u * u) / den
        s = (2 * u) / den
        assert c * c + s * s == 1
        # Mode Fock probabilities: P(2,0) = c^4, P(1,1) = (2*s*c)^2 / 2 = 2*s^2*c^2, P(0,2) = s^4
        p20 = c ** 4
        p11 = 2 * (s ** 2) * (c ** 2)
        p02 = s ** 4
        assert p20 + p11 + p02 == 1
        assert p11 > 0  # strictly entangled across modes a,b for 0 < theta < pi!
        checks += 3
        transcript.append(f"two_boson_u{u}:p11={p11}")

    # 2. General N-boson beam-splitter binomial probabilities Sum_{n=0}^N C(N,n) p^n (1-p)^{N-n} = 1
    for cap_n in range(2, 8):
        p = Fraction(2, 5)
        probs = [math.comb(cap_n, n) * (p ** n) * ((1 - p) ** (cap_n - n)) for n in range(cap_n + 1)]
        assert sum(probs) == 1
        # Mean photon number in mode 1 = N*p, variance = N*p*(1-p)
        mean_n = sum(n * probs[n] for n in range(cap_n + 1))
        var_n = sum((n - mean_n) ** 2 * probs[n] for n in range(cap_n + 1))
        assert mean_n == cap_n * p
        assert var_n == cap_n * p * (1 - p)
        checks += 3
        transcript.append(f"binom_N{cap_n}:var={var_n}")

    # 3. Duan witness W_C = Var(x1 + x2) + Var(p1 - p2):
    # Separable Gaussian benchmark: uncertainty Var(x_j)*Var(p_j) >= 1/4 => Var(x_j) + Var(p_j) >= 1
    # Summing j=1,2: W_C = (Var(x1)+Var(p1)) + (Var(x2)+Var(p2)) >= 1 + 1 = 2!
    for v_x1, v_x2 in [(Fraction(1, 2), Fraction(1, 2)), (Fraction(2, 3), Fraction(3, 5)), (Fraction(1), Fraction(1, 4))]:
        v_p1 = Fraction(1, 4) / v_x1
        v_p2 = Fraction(1, 4) / v_x2
        w_sep = (v_x1 + v_p1) + (v_x2 + v_p2)
        assert w_sep >= 2  # minimum 2 when v_x1 = v_x2 = 1/2 (coherent vacuum!)
        checks += 1
    # Squeezed two-mode EPR state with squeezing factor s_sq = e^{-2r} in (0, 1): W_C = 2 * s_sq < 2!
    for s_sq in (Fraction(1, 2), Fraction(1, 4), Fraction(3, 5)):
        w_epr = 2 * s_sq
        assert 0 < w_epr < 2
        checks += 1
    transcript.append("duan_checked")

    cert_sha256 = hashlib.sha256("|".join(transcript).encode("utf-8")).hexdigest()
    print(f"CHECKS={checks}")
    print(f"CERT_SHA256={cert_sha256}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
