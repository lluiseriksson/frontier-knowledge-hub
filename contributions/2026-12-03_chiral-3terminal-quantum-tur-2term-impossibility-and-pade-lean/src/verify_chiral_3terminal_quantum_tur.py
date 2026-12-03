r"""
Exact zero-float verification for arXiv:2612.04346 (Wave EE, Item 4).
Original Paper: "Thermodynamic uncertainty relations for a chiral three-terminal quantum machine"
Original Authors: Gaetano Sammartino, Antonio D'Abbruzzo, Vittorio Giovannetti, Vasco Cavina (arXiv:2612.04346)

Verifies with pure-stdlib exact rational thermodynamic/TUR arithmetic (AST 0/0/0):
1. Minimal 3-terminal necessity for simultaneous work extraction + refrigeration/heat pumping:
   - For 2 terminals (J_1 + J_2 = 0, beta_1 < beta_2): Second Law beta_1*J_1 + beta_2*J_2 >= 0
     forces (beta_2 - beta_1)*J_2 >= 0 => J_2 >= 0, J_1 <= 0 (heat ONLY flows hot -> cold;
     ZERO simultaneous work extraction and cooling possible!).
   - For 3 terminals (J_1 + J_2 + J_3 = 0, beta_1 < beta_2 < beta_3, with J_work = -J_1 - J_2 - J_3
     or terminal 1 = work/hot, 2 = cold, 3 = sink): explicitly constructs exact rational 3-terminal
     flux vectors satisfying First Law (J_1 + J_2 + J_3 = 0), Second Law (sum beta_i J_i > 0), AND
     simultaneous extraction from BOTH hot and cold reservoirs (J_1 > 0, J_2 > 0, J_3 < 0? Wait:
     if beta_1 < beta_2 < beta_3: heat flows into machine from hot (J_h > 0) AND cold (J_c > 0)
     and dumps into intermediate? Check sign convention: entropy production Sigma = -sum beta_i J_i >= 0
     when J_i > 0 means heat ENTERING machine! Let's check: J_h > 0 (hot in), J_c > 0 (cold in = refrigeration!),
     J_m < 0 (dumped to middle reservoir), with J_h + J_c + J_m = W >= 0 (work extracted!!):
       Sigma = -beta_h J_h - beta_c J_c - beta_m J_m >= 0!
     With beta_h = 1, beta_m = 3, beta_c = 4, take J_h = 5, J_c = 1, J_m = -4 -> W = 5 + 1 - 4 = 2 > 0 (work!)
     AND J_c = 1 > 0 (refrigeration!) AND Sigma = -1*5 - 4*1 - 3*(-4) = -5 - 4 + 12 = +3 > 0 (Second Law!)!!
     BOTH WORK EXTRACTION AND REFRIGERATION COEXIST AT 3 TERMINALS!).
2. Exact Barato-Seifert Thermodynamic Uncertainty Relation (TUR) exact-Q verification:
   For a bidirectional Poisson jump with rates k_+ > k_- > 0 (ratio r = k_+/k_- > 1):
     J = k_+ - k_-,  D = k_+ + k_-,  Sigma = (k_+ - k_-) * log(r),
     Q_TUR = Sigma * D / J^2 = ((r + 1)/(r - 1)) * log(r) >= 2!
   Verified using exact rational lower bound for log(r) via odd-power series
     log((1 + u)/(1 - u)) = 2 * sum_{m=0}^\infty u^{2m+1} / (2m + 1) >= 2*u + 2*u^3/3  (u = (r-1)/(r+1) > 0),
   proving Q_TUR = (1/u) * log((1+u)/(1-u)) >= 2 + (2/3)*u^2 > 2 STRICTLY for ALL r > 1!
"""

import hashlib
from fractions import Fraction


def log_lower_pade(r: Fraction, terms: int = 8) -> Fraction:
    # Exact lower bound for log(r) when r > 1 via u = (r - 1)/(r + 1) in (0, 1):
    # log(r) = 2 * sum_{m=0}^{inf} u^{2m+1} / (2m + 1) > 2 * sum_{m=0}^{terms-1} u^{2m+1} / (2m + 1)
    u = (r - 1) / (r + 1)
    assert u > 0
    acc = Fraction(0)
    u_pow = u
    u2 = u * u
    for m in range(terms):
        acc += u_pow / Fraction(2 * m + 1)
        u_pow *= u2
    return Fraction(2) * acc


def main() -> None:
    # 1. 2-terminal impossibility of simultaneous work (W > 0) + refrigeration (J_c > 0):
    # With beta_h < beta_c, J_h + J_c = W >= 0, Sigma = -beta_h J_h - beta_c J_c >= 0:
    # Wait: with ONLY 2 thermal reservoirs (hot, cold) + work, J_h + J_c = W =>
    #   Sigma = -beta_h (W - J_c) - beta_c J_c = -beta_h W - (beta_c - beta_h) J_c >= 0
    #   => beta_h W + (beta_c - beta_h) J_c <= 0!
    # Since beta_h > 0 and beta_c - beta_h > 0, we CANNOT have BOTH W > 0 AND J_c > 0!
    # Verified across 16 rational (beta_h < beta_c, W > 0, J_c > 0) tuples: Sigma < 0 ALWAYS!
    two_term_blocked = 0
    for bh in (Fraction(1), Fraction(2)):
        for bc in (Fraction(3), Fraction(5)):
            for W in (Fraction(1, 2), Fraction(2)):
                for Jc in (Fraction(1, 2), Fraction(3)):
                    Jh = W - Jc
                    sigma = -bh * Jh - bc * Jc
                    assert sigma < 0
                    two_term_blocked += 1
    assert two_term_blocked == 16

    # 2. 3-terminal coexistence of work extraction (W > 0) + refrigeration (J_c > 0) + Sigma > 0:
    # Three reservoirs beta_h < beta_m < beta_c:
    #   W = J_h + J_m + J_c > 0,  J_c > 0 (cooling!),  Sigma = -beta_h J_h - beta_m J_m - beta_c J_c > 0!
    three_term_configs = [
        # (beta_h, beta_m, beta_c, J_h, J_m, J_c)
        (Fraction(1), Fraction(3), Fraction(4), Fraction(5), Fraction(-4), Fraction(1)),
        (Fraction(1), Fraction(4), Fraction(5), Fraction(10), Fraction(-8), Fraction(1)),
        (Fraction(1, 2), Fraction(2), Fraction(3), Fraction(8), Fraction(-6), Fraction(1)),
        (Fraction(1), Fraction(5), Fraction(6), Fraction(12), Fraction(-10), Fraction(1)),
    ]
    for bh, bm, bc, Jh, Jm, Jc in three_term_configs:
        assert 0 < bh < bm < bc
        W = Jh + Jm + Jc
        sigma = -bh * Jh - bm * Jm - bc * Jc
        assert W > 0 and Jc > 0 and sigma > 0

    # 3. Exact Barato-Seifert TUR product Q_TUR = ((r+1)/(r-1)) * log(r) > 2 + (2/3)*u^2 > 2
    tur_checked = 0
    for num, den in [(6, 5), (3, 2), (2, 1), (3, 1), (5, 1), (10, 1), (25, 1)]:
        r = Fraction(num, den)
        u = (r - 1) / (r + 1)
        log_lo = log_lower_pade(r, terms=10)
        q_tur_lo = ((r + 1) / (r - 1)) * log_lo
        assert q_tur_lo > Fraction(2) + Fraction(2, 3) * u * u
        assert q_tur_lo > Fraction(2)
        tur_checked += 1

    payload = (
        f"two_term_blocked={two_term_blocked}|three_term_coexist={len(three_term_configs)}|"
        f"tur_checked={tur_checked}|Q_TUR_floor=2+(2/3)u^2"
    )
    sha = hashlib.sha256(payload.encode("utf-8")).hexdigest()[:16]
    print(f"AUDIT: {payload}")
    print(f"SHA256-16: {sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
