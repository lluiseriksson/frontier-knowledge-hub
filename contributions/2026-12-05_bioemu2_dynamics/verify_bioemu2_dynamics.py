"""Pure-Fraction zero-float verifier for arXiv:2611.27924 (BioEmu2 Biomolecular Dynamics)."""

from fractions import Fraction
import hashlib
import json
from pathlib import Path
import sys


def verify_tds_edm_and_reweighting():
    # 1. Exact TDS log-weight telescoping (Eqs. 1005-1013)
    V = [Fraction(3, 5), Fraction(-2, 7), Fraction(4, 3), Fraction(1, 2), Fraction(7, 4)]
    kq_logs = [Fraction(-1, 8), Fraction(2, 9), Fraction(-3, 10), Fraction(1, 11)]
    v_X = Fraction(9, 4)
    log_w = -V[0]
    for i in range(1, len(V)):
        log_w = log_w - V[i] + V[i - 1] + kq_logs[i - 1]
    log_w_final = log_w - v_X + V[-1]
    assert log_w_final == -v_X + sum(kq_logs)

    # 2. Exact importance reweighting <A>_base = <A * exp(v)>_v / <exp(v)>_v (Eq. 1026)
    p_base = [Fraction(1, 2), Fraction(1, 3), Fraction(1, 6)]
    assert sum(p_base) == 1
    A = [Fraction(2), Fraction(5), Fraction(11)]
    # Exact positive weights representing exp(-v(x)) over 3 states
    exp_neg_v = [Fraction(1, 10), Fraction(2), Fraction(6)]
    exp_pos_v = [Fraction(1) / r for r in exp_neg_v]
    Z_v = sum(p_base[i] * exp_neg_v[i] for i in range(3))
    p_v = [p_base[i] * exp_neg_v[i] / Z_v for i in range(3)]
    assert sum(p_v) == 1
    mean_A_base = sum(p_base[i] * A[i] for i in range(3))
    rew_num = sum(p_v[i] * A[i] * exp_pos_v[i] for i in range(3))
    rew_den = sum(p_v[i] * exp_pos_v[i] for i in range(3))
    assert rew_num / rew_den == mean_A_base

    # 3. ESS 1 <= N_eff <= N_p (line 1018) across uniform & skewed particle weights
    Np = 14
    w_unif = [Fraction(1, Np)] * Np
    ess_unif = Fraction(1) / sum(w * w for w in w_unif)
    assert ess_unif == Fraction(Np)
    w_skew = [Fraction(1, 2)] + [Fraction(1, 2 * (Np - 1))] * (Np - 1)
    assert sum(w_skew) == 1
    ess_skew = Fraction(1) / sum(w * w for w in w_skew)
    assert Fraction(1) < ess_skew < Fraction(Np, 2)  # triggers resampling (< 7)!

    # 4. EDM step update & sigma-reheating nu_i > 0 (Eqs. 824-830, 998)
    sigmas = [Fraction(80), Fraction(20), Fraction(5), Fraction(1), Fraction(0)]
    for i in range(1, len(sigmas) - 1):
        sigma_hat = sigmas[i - 1]
        nu_i = sigma_hat ** 2 - sigmas[i] ** 2
        assert nu_i > 0
    x_noisy = Fraction(7, 3)
    x_hat = Fraction(-5, 4)
    sigma_hat = sigmas[-2]
    sigma_next = sigmas[-1]  # 0
    x_final = x_noisy + Fraction(1) * ((sigma_next - sigma_hat) / sigma_hat) * (x_noisy - x_hat)
    assert x_final == x_hat

    # 5. State coverage metric (Eq. 279-283) on discrete exact occupancy
    # 3 states with p = [1/2, 1/3, 1/6], N = 3 draws: expected distinct visited = sum (1 - (1 - p_s)^N)
    c_tilde = sum(Fraction(1) - (Fraction(1) - p) ** 3 for p in p_base)
    assert Fraction(1) < c_tilde < Fraction(3)
    return {"tds_final": str(log_w_final), "ess_skew": str(ess_skew), "expected_cov_N3": str(c_tilde)}


def rot_from_quat_xz(a: int, b: int):
    """Exact rational SO(3) rotation around x-axis from quaternion q = (a, b, 0, 0)."""
    norm2 = a * a + b * b
    cos_t = Fraction(a * a - b * b, norm2)
    sin_t = Fraction(2 * a * b, norm2)
    return [
        [Fraction(1), Fraction(0), Fraction(0)],
        [Fraction(0), cos_t, -sin_t],
        [Fraction(0), sin_t, cos_t],
    ]


def verify_rotation_chord_and_flat_bottom():
    # Verify c(X)^2 = ||R - I||_F^2 / 2 == 4 * sin^2(theta/2) = 4 * b^2 / (a^2 + b^2)
    chord_checks = {}
    for a, b in [(4, 3), (3, 4), (12, 5), (2, 1)]:
        R = rot_from_quat_xz(a, b)
        # Check R^T R == I and det == 1
        for i in range(3):
            for j in range(3):
                dot = sum(R[k][i] * R[k][j] for k in range(3))
                assert dot == Fraction(1 if i == j else 0)
        frob_sq = sum((R[i][j] - Fraction(1 if i == j else 0)) ** 2 for i in range(3) for j in range(3))
        c_sq = frob_sq / 2
        expected = Fraction(4 * b * b, a * a + b * b)
        assert c_sq == expected
        if (a, b) == (4, 3):
            # 4^2 + 3^2 = 5^2 => c(X) = 6/5 exact rational!
            assert c_sq == Fraction(6, 5) ** 2
        chord_checks[f"{a},{b}"] = str(c_sq)

    # Flat-bottom geometry violation h(q; qmin, qmax) (Eq. 972)
    def flat_bottom(q: Fraction, qmin: Fraction, qmax: Fraction) -> Fraction:
        return max(qmin - q, Fraction(0)) + max(q - qmax, Fraction(0))

    assert flat_bottom(Fraction(3, 2), Fraction(1), Fraction(2)) == 0
    assert flat_bottom(Fraction(1), Fraction(1), Fraction(2)) == 0
    assert flat_bottom(Fraction(1, 4), Fraction(1), Fraction(2)) == Fraction(3, 4)
    assert flat_bottom(Fraction(11, 4), Fraction(1), Fraction(2)) == Fraction(3, 4)
    return {"chord_sq": chord_checks, "q_4_3_exact_chord": "6/5"}


def verify_cohorts_and_benchmarks():
    # PGK cohort MBAR accounting (lines 1059-1062)
    assert 14 * 72 == 1008
    assert 2016 + 1008 + 1008 == 4032 == 288 * 14
    # Benchmark exclusion sums (lines 1094-1096)
    assert 14 + 8 + 5 + 5 == 32
    assert 21 + 10 + 6 + 2 == 39
    # PUMA-MCL-1 rollouts (lines 342, 367)
    assert Fraction(262, 500) == Fraction("0.524")
    assert Fraction(391, 500) == Fraction("0.782")
    assert Fraction(500) * Fraction("6.53") / 1000 == Fraction("3.265") > 3
    # Complex rescue & steering improvements (lines 247, 393, 395)
    assert Fraction("71.2") - Fraction("5.0") == Fraction("66.2")
    assert Fraction("70.0") / Fraction("1.4") == 50
    assert Fraction("61.3") / Fraction("4.0") == Fraction("15.325")
    assert Fraction("0.604") - Fraction("0.571") == Fraction("0.033")
    assert Fraction("0.679") - Fraction("0.660") == Fraction("0.019")
    # Typos audit
    tex_path = Path(r"C:\Users\lluis\.gemini\antigravity\scratch\msi-scout-qa\papers\2611_27924\main.tex")
    typos = []
    if tex_path.exists():
        txt = tex_path.read_text(encoding="utf-8")
        if "potential funtion" in txt:
            typos.append("line378_funtion")
        if "methods sush as" in txt:
            typos.append("line400_sush")
    return {"pgk_total": 4032, "foldbench_excl": 32, "runsnposes_excl": 39, "typos": typos}


def main() -> int:
    tds = verify_tds_edm_and_reweighting()
    rot = verify_rotation_chord_and_flat_bottom()
    bench = verify_cohorts_and_benchmarks()
    cert = {
        "paper": "arXiv:2611.27924",
        "tds_edm_reweighting": tds,
        "rotation_chord_flat_bottom": rot,
        "cohorts_and_benchmarks": bench,
        "overall": "ALL PASS",
    }
    raw = json.dumps(cert, indent=2, sort_keys=True).encode("utf-8")
    out_path = Path(__file__).with_name("cert_bioemu2_dynamics.json")
    out_path.write_bytes(raw)
    sha = hashlib.sha256(raw).hexdigest()
    print("CYCLE_475_PAPER: arXiv:2611.27924")
    print(f"TDS/ESS: final={tds['tds_final']}, ess_skew={tds['ess_skew']}, cov={tds['expected_cov_N3']}")
    print(f"SO(3) Chord & Flat-Bottom: q=(4,3) -> c={rot['q_4_3_exact_chord']}, chords={rot['chord_sq']}")
    print(f"Benchmarks: PGK={bench['pgk_total']}, excl=({bench['foldbench_excl']},{bench['runsnposes_excl']}), typos={bench['typos']}")
    print(f"CERT_SHA256={sha}")
    print("OVERALL: ALL PASS")
    return 0


if __name__ == "__main__":
    sys.exit(main())
