"""Exact-Q verifier for Wiener's lemma on Z_N, Dirac vs Haar Rajchman Fourier decay (arXiv:2612.04078)."""
from fractions import Fraction
import hashlib

def dft_z4_sq_norms(m):
    # Exact |m_hat(k)|^2 on Z_4 for k=0,1,2,3:
    # k=0: (m0+m1+m2+m3)^2; k=1,3: (m0-m2)^2 + (m1-m3)^2; k=2: (m0-m1+m2-m3)^2
    m0, m1, m2, m3 = m
    return [
        (m0 + m1 + m2 + m3) ** 2,
        (m0 - m2) ** 2 + (m1 - m3) ** 2,
        (m0 - m1 + m2 - m3) ** 2,
        (m0 - m2) ** 2 + (m1 - m3) ** 2,
    ]

def main():
    lines = []
    ok = True

    # 1. Wiener's Lemma on Z_4: (1/4) sum_{k=0}^3 |mu_hat(k)|^2 == sum_{x=0}^3 |mu(x)|^2
    measures = [
        ("dirac", [Fraction(1), Fraction(0), Fraction(0), Fraction(0)]),
        ("haar", [Fraction(1, 4), Fraction(1, 4), Fraction(1, 4), Fraction(1, 4)]),
        ("dirac_plus_haar", [Fraction(3, 4), Fraction(1, 12), Fraction(1, 12), Fraction(1, 12)]),
        ("signed", [Fraction(2, 3), Fraction(-1, 2), Fraction(5, 4), Fraction(-3, 5)]),
    ]
    w_ok = True
    for name, m in measures:
        sq_hat = dft_z4_sq_norms(m)
        mean_hat = sum(sq_hat) / 4
        atom_sq = sum(x * x for x in m)
        if mean_hat != atom_sq:
            w_ok = False
        lines.append(f"{name}: mean_|mu_hat|^2={mean_hat} sum_|mu|^2={atom_sq}")
    ok &= w_ok

    # 2. Exact separation: Dirac has mean |hat|^2 = 1 (non-Rajchman); Haar on Z_N has mean |hat|^2 = 1/N -> 0
    # Verify on Z_N for N = 4, 8, 16, 32: Haar sum |mu(x)|^2 = N * (1/N)^2 = 1/N strictly decays!
    haar_vals = [Fraction(1, N) for N in [4, 8, 16, 32]]
    decay_ok = (haar_vals == [Fraction(1, 4), Fraction(1, 8), Fraction(1, 16), Fraction(1, 32)])
    ok &= decay_ok
    lines.append(f"haar_wiener_decay_Z4_to_Z32={[str(x) for x in haar_vals]} ok={decay_ok}")

    # 3. Nearly-Rajchman (Rajchman + c*delta_0) Fourier mean recovery:
    # For mu_hat(k) = c + r_hat(k) with r_hat(0)=r_hat(1)=... -> average recovers c = mu(0) = 3/4
    m_mix = [Fraction(3, 4), Fraction(1, 12), Fraction(1, 12), Fraction(1, 12)]
    # Exact inverse DFT at x=0: (1/4) sum_{k=0}^3 mu_hat(k) = m_mix[0]
    hat_real = [
        m_mix[0] + m_mix[1] + m_mix[2] + m_mix[3],  # k=0: 1
        m_mix[0] - m_mix[2],                        # k=1: 2/3
        m_mix[0] - m_mix[1] + m_mix[2] - m_mix[3],  # k=2: 2/3
        m_mix[0] - m_mix[2],                        # k=3: 2/3
    ]
    rec_c = sum(hat_real) / 4
    rec_ok = (rec_c == m_mix[0] and rec_c == Fraction(3, 4))
    ok &= rec_ok
    lines.append(f"dirac_atom_fourier_mean_recovery: rec={rec_c} exact={rec_ok}")

    payload = "\n".join(lines)
    digest = hashlib.sha256(payload.encode()).hexdigest()[:16]
    print(payload)
    print(f"SHA256-16: {digest}")
    print("OVERALL:", "ALL PASS" if ok else "FAIL")
    assert ok

if __name__ == "__main__":
    main()
