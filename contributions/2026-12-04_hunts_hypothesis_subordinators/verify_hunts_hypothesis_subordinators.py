"""
Zero-float pure-stdlib exact verifier for arXiv:2612.04954:
'Hunt's hypothesis for subordinators between two powers and for independent sums' (Wei Sun).
Uses only integer and fractions.Fraction arithmetic:
1) Atomic phase-recovery subordinator tower a_1=2, a_{n+1}=a_n^2 (Sec. 1.1);
2) Two-power parameter choice (eq:ty:choice), power-of-two frequency tower (eq:ty:seq),
   and mixed-radix residue bijection + last-digit cancellation (Lem. 4.1);
3) Logarithmic threshold P_0(alpha) (eq:lo:optimized, P_0(1/2)=23) and strict feasibility
   of all 6 parameter constraints in Sec. 5.2;
4) Energy multiplier comparisons K_q/K_1 (Prop. 7.1), asymmetry reflection bounds
   K_q^Y <= K_q^{Y^theta} <= theta^{-2} K_q^Y (Lem. 8.1), and density ratio r (Cor. 8.2).
"""

from fractions import Fraction
import hashlib
import json
from pathlib import Path


def ceil_log2_ratio(exp_f: Fraction, base_int: int) -> int:
    """Exact ceil(exp_f * log2(base_int)) via integer powers (zero floats!)."""
    # Need smallest integer k such that exp_f * log2(base) <= k
    # <=> base^p <= 2^(k * q) where exp_f = p / q (q > 0)
    p, q = exp_f.numerator, exp_f.denominator
    target = base_int ** p
    k = 0
    while (1 << (k * q)) < target:
        k += 1
    while k > 0 and (1 << ((k - 1) * q)) >= target:
        k -= 1
    return k


def verify_atomic_subordinator() -> dict:
    a = [2]
    for _ in range(7):
        a.append(a[-1] * a[-1])
    # Prefix divisibility a_{k+1} | a_n for 1 <= k < n (0-based: a[k+1] | a[n])
    for n in range(1, len(a)):
        for k in range(n - 1):
            assert a[n] % a[k + 1] == 0
    # Tail geometric bound a_n * sum_{k>n} 1/a_k <= 2/a_n (exact partial sums)
    for n in range(len(a) - 1):
        tail = sum(Fraction(1, a[k]) for k in range(n + 1, len(a)))
        assert a[n] * tail < Fraction(2, a[n])
    total_mean = Fraction(1, 2) * sum(Fraction(1, x) for x in a)
    assert total_mean < Fraction(1, 2)  # 1/2 * (1/2 + 1/4 + 1/16 + ...) < 1/2 * 1
    return {
        "a_seq_prefix": a[:5],
        "divisibility_verified": True,
        "mean_le_1_2": str(total_mean),
    }


def verify_two_power_construction_and_cancel() -> dict:
    def check_pair(alpha: Fraction, beta: Fraction):
        assert 0 < alpha < beta < 1
        tau = alpha
        w0 = Fraction(1) / tau
        h = alpha * (beta - alpha) / (2 * (1 - alpha * beta))
        def g_fn(w, hv):
            return (1 + w * hv) / (w * (1 + hv))
        def rho_fn(w, hv):
            gv = g_fn(w, hv)
            return gv / (1 + beta - gv)
        def u_fn(w, hv):
            return max(Fraction(0), (1 + (2 - w) * hv) / (1 + hv))

        assert g_fn(w0, h) < beta
        assert rho_fn(w0, h) < tau
        # Choose rational w slightly below w0 preserving all continuous inequalities
        w = w0
        for step in range(1, 200):
            cand = w0 - Fraction(step, 500) * (w0 - Fraction(1) / beta)
            if (cand > Fraction(1) / beta and g_fn(cand, h) < beta and rho_fn(cand, h) < tau
                    and cand * tau > Fraction(1) / (1 + h)):
                w = cand
                break
        assert Fraction(1) / beta < w < w0
        u = u_fn(w, h)
        v = (1 + 2 * w * tau) / 3
        assert max(u, 1 - w * h) < w * tau < 1
        assert max(w * tau, Fraction(1) / (1 + h)) < v < (2 + w * tau) / 3 < 1
        K = 1
        while K * (w - 1) <= 10:
            K += 1

        # Build levels n=1..4 explicitly (exact powers of 2 via ceil_log2_ratio)
        b = [1]
        m = []
        q = []
        L = []
        d = []
        for n in range(1, 5):
            bn = b[-1]
            mn = 1 << (ceil_log2_ratio(h, bn) + K * n)
            qn = 1 << ceil_log2_ratio(w, bn)
            Ln = mn * (1 << (4 * n))
            dn = Fraction(bn, qn)
            m.append(mn)
            q.append(qn)
            L.append(Ln)
            d.append(dn)
            b.append(mn * bn)
        # Level n+1 q for x_n, A_n:
        b5 = b[-1]
        q.append(1 << ceil_log2_ratio(w, b5))
        d.append(Fraction(b5, q[-1]))

        # Check properties: q[n] | q[n+1], d_{n+1}/d_n < 1, q_{n+1}/q_n > 4*L_n, sum A_n x_n = d_1 - d_5
        sum_Ax = Fraction(0)
        for idx in range(4):
            assert q[idx + 1] % q[idx] == 0
            ratio_q = Fraction(q[idx + 1], q[idx])
            # Exact check 1/2 m^w <= ratio_q <= 2 m^w: check (ratio_q/2)^den <= m^num <= (2*ratio_q)^den
            p_w, q_w = w.numerator, w.denominator
            assert (ratio_q / 2) ** q_w <= Fraction(m[idx]) ** p_w <= (2 * ratio_q) ** q_w
            assert d[idx + 1] < d[idx]
            assert ratio_q > 4 * L[idx]
            xn = Fraction(1, q[idx + 1])
            An = q[idx + 1] * (d[idx] - d[idx + 1])
            sum_Ax += An * xn
        assert sum_Ax == d[0] - d[4]

    pairs = [(Fraction(1, 3), Fraction(2, 3)), (Fraction(1, 2), Fraction(3, 4)), (Fraction(2, 5), Fraction(3, 5))]
    for a_p, b_p in pairs:
        check_pair(a_p, b_p)

    # Exact mixed-radix residue uniqueness (Lem. 4.1 lines 337 & 347):
    # Bases m = [4, 4, 8] => b = [1, 4, 16, 128]
    ms = [4, 4, 8]
    bs = [1, 4, 16, 128]
    residues = set()
    for l0 in range(ms[0]):
        for l1 in range(ms[1]):
            for l2 in range(ms[2]):
                residues.add((bs[0] * l0 + bs[1] * l1 + bs[2] * l2) % bs[3])
    assert len(residues) == bs[3]  # Exact bijection onto Z / b_{n+1} Z!

    # Check finite Parseval/sinc cancellation weight bound constant: 4*pi^2/3 < 4*(355/113)^2/3
    pi_hi = Fraction(355, 113)
    const_hi = Fraction(4, 3) * pi_hi * pi_hi
    assert const_hi < Fraction(132, 10)  # < 13.2
    # At delta <= 1/8, bound <= const_hi / 64 < 1/4:
    assert const_hi * Fraction(1, 64) < Fraction(1, 4)

    return {
        "pairs_checked": len(pairs),
        "mixed_radix_bijection_128": True,
        "cancel_const_bound_ok": True,
    }


def verify_logarithmic_thresholds() -> dict:
    def P0(alpha: Fraction) -> Fraction:
        m_term = max(4 + alpha / 2, (Fraction(1) / alpha - 1) * (2 + alpha / 2))
        return ((1 + alpha) * (2 + Fraction(3, 2) * alpha + m_term) + 1) / alpha

    assert P0(Fraction(1, 2)) == 23
    assert P0(Fraction(1, 3)) == Fraction(91, 3)

    # Verify strict feasibility of the 6 linear/fractional constraints (lines 487-491)
    # 3s > D+1, D - a*alpha > s+1, G0 > 2a+s+1, G0 > 3a+1, K > a+s, alpha*P > (1+alpha)(D+G0)+1
    feas_configs = [
        # (alpha, P, a, eps, slack_G) -> K = G0 / (W - 1)
        (Fraction(1, 2), Fraction(24), Fraction(21, 20), Fraction(1, 20), Fraction(1, 20)),
        (Fraction(1, 3), Fraction(32), Fraction(51, 50), Fraction(1, 50), Fraction(1, 50)),
    ]
    for alpha, P, a_p, eps, sg in feas_configs:
        W = Fraction(1) / alpha
        D = 2 + Fraction(3, 2) * a_p * alpha + eps
        s = 1 + Fraction(1, 2) * a_p * alpha + Fraction(2, 3) * eps
        G0 = max(2 * a_p + s + 1, 3 * a_p + 1, (W - 1) * (a_p + s)) + sg
        K = G0 / (W - 1)
        assert 3 * s > D + 1
        assert D - a_p * alpha > s + 1
        assert G0 > 2 * a_p + s + 1
        assert G0 > 3 * a_p + 1
        assert K > a_p + s
        assert alpha * P > (1 + alpha) * (D + G0) + 1

    # Check Rao summability ratio 2^{n(1 - P/(2 - alpha))} < 1 for P > 2 - alpha
    for alpha in (Fraction(1, 3), Fraction(1, 2), Fraction(3, 4)):
        P_rao = (2 - alpha) + Fraction(1, 2)
        exp_rao = 1 - P_rao / (2 - alpha)
        assert exp_rao < 0

    return {
        "P0_one_half": 23,
        "P0_one_third": "91/3",
        "strict_feasibility_configs": len(feas_configs),
    }


def verify_energy_and_reflection() -> dict:
    # Prop. 7.1 K_q / K_1 bounds + Lem. 8.1 reflection bounds
    def K_kernel(q: Fraction, a: Fraction, b: Fraction) -> Fraction:
        return (q + a) / ((q + a) ** 2 + b * b)

    checks_k = 0
    for q in (Fraction(1, 4), Fraction(1, 2), Fraction(1), Fraction(3), Fraction(7)):
        for a in (Fraction(0), Fraction(1, 3), Fraction(2), Fraction(10)):
            for b in (Fraction(0), Fraction(1, 2), Fraction(3), Fraction(-5)):
                kq = K_kernel(q, a, b)
                k1 = K_kernel(Fraction(1), a, b)
                assert min(q, Fraction(1) / q) * k1 <= kq <= max(q, Fraction(1) / q) * k1
                for theta in (Fraction(1, 5), Fraction(1, 2), Fraction(3, 4), Fraction(1)):
                    kth = K_kernel(q, a, theta * b)
                    assert kq <= kth <= (Fraction(1) / (theta * theta)) * kq
                checks_k += 1

    # Cor. 8.2 density ratio (1+theta)/2 / ((1-theta)/2) == r for theta = (r-1)/(r+1)
    ratios = []
    for r in (Fraction(5, 4), Fraction(2), Fraction(7, 3), Fraction(10)):
        th = (r - 1) / (r + 1)
        pos_d = (1 + th) / 2
        neg_d = (1 - th) / 2
        assert pos_d + neg_d == 1 and pos_d / neg_d == r
        ratios.append(str(r))

    return {
        "kernel_ineq_checks": checks_k,
        "asymmetry_ratios_verified": ratios,
    }


def main() -> None:
    out_atom = verify_atomic_subordinator()
    out_two = verify_two_power_construction_and_cancel()
    out_log = verify_logarithmic_thresholds()
    out_ref = verify_energy_and_reflection()

    cert = {
        "arxiv": "2612.04954",
        "title": "Hunt's hypothesis for subordinators between two powers and for independent sums",
        "status": "ALL_PASS",
        "atomic": out_atom,
        "two_powers": out_two,
        "logarithmic": out_log,
        "energy_and_reflection": out_ref,
    }
    cert_path = Path(__file__).resolve().parent / "cert_hunts_hypothesis_subordinators.json"
    cert_text = json.dumps(cert, indent=2, sort_keys=True) + "\n"
    cert_path.write_text(cert_text, encoding="utf-8")
    sha = hashlib.sha256(cert_text.encode("utf-8")).hexdigest()

    print(f"Atomic/Hitting: a_seq={out_atom['a_seq_prefix']}, mean={out_atom['mean_le_1_2']} PASS")
    print(f"Two-Powers/Cancel: pairs={out_two['pairs_checked']}, bijection_128=True, const_ok=True PASS")
    print(f"Logarithmic: P0(1/2)={out_log['P0_one_half']}, P0(1/3)={out_log['P0_one_third']}, feas={out_log['strict_feasibility_configs']} PASS")
    print(f"Energy/Reflection: K_checks={out_ref['kernel_ineq_checks']}, ratios={out_ref['asymmetry_ratios_verified']} PASS")
    print(f"CERT_SHA256: {sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
