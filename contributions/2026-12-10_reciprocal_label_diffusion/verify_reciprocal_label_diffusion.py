"""Exact zero-float verifier for arXiv:2612.08537 (Reciprocal Label Diffusion)."""
from __future__ import annotations

from fractions import Fraction
import hashlib
import json


def main() -> None:
    checks_passed = 0

    # Check 1: Pythagorean schedule alpha_bar_t = (3/5)^2 = 9/25 => 1 - alpha_bar_t = (4/5)^2 = 16/25 & exact forward/denoise recovery (eq:forward_diffusion, eq:denoised_logits)
    r_a = Fraction(3, 5)
    r_b = Fraction(4, 5)
    assert r_a ** 2 + r_b ** 2 == Fraction(1)
    z0 = [Fraction(2), Fraction(-1), Fraction(1, 2)]
    eps = [Fraction(-1, 2), Fraction(3, 2), Fraction(1)]
    zt = [r_a * zi + r_b * ei for zi, ei in zip(z0, eps)]
    z0_hat = [(zti - r_b * ei) / r_a for zti, ei in zip(zt, eps)]
    assert z0_hat == z0
    checks_passed += 1

    # Check 2: Reverse DDPM mean prediction mu_phi at exact schedule sqrt(alpha_t) = 4/5, alpha_t = 16/25 (eq:mu)
    r_alpha = Fraction(4, 5)
    alpha_t = r_alpha ** 2
    assert alpha_t == Fraction(16, 25)
    mu_phi = [(zti - ((Fraction(1) - alpha_t) / r_b) * ei) / r_alpha for zti, ei in zip(zt, eps)]
    # Check finite exact step: z_t = [4/5, 3/5, 11/10], coeff = (9/25)/(4/5) = 9/20:
    assert zt == [Fraction(4, 5), Fraction(3, 5), Fraction(11, 10)]
    assert mu_phi == [Fraction(41, 32), Fraction(-3, 32), Fraction(13, 16)]
    checks_passed += 1

    # Check 3: Probability simplex guidance loss ||p_hat - f_theta||_2^2 >= 0 & zero at agreement (eq:guidance_loss)
    p_hat = [Fraction(7, 10), Fraction(1, 5), Fraction(1, 10)]
    p_clf = [Fraction(1, 2), Fraction(3, 10), Fraction(1, 5)]
    assert sum(p_hat) == Fraction(1) and sum(p_clf) == Fraction(1)
    l_guide = sum((a - b) ** 2 for a, b in zip(p_hat, p_clf))
    assert l_guide == Fraction(1, 25) + Fraction(1, 100) + Fraction(1, 100) == Fraction(3, 50) > Fraction(0)
    checks_passed += 1

    payload = {
        "arxiv_id": "2612.08537",
        "checks": checks_passed,
        "mu_phi0": str(mu_phi[0]),
        "l_guide": str(l_guide),
    }
    cert_sha = hashlib.sha256(json.dumps(payload, sort_keys=True).encode("utf-8")).hexdigest()
    print(f"CHECKS={checks_passed}")
    print(f"CERT_SHA256={cert_sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
