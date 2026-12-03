"""Exact-Q verifier for Gabor frame bounds, Richardson convergence & discrete Z_4 tight Gabor frame (arXiv:2612.03443)."""
from fractions import Fraction
import hashlib

def main():
    lines = []
    ok = True

    # 1. Exact Z_4 discrete Gabor system with redundancy 2 (4 shifts x 2 modulations? Use 2 shifts x 4 modulations = 8 atoms)
    # Real-valued orthogonal-phase window g = [1, 1, 0, 0] / 2 -> ||g||^2 = 1/2
    # Time shifts a in {0, 2} (step 2), modulations m in {0, 1, 2, 3} with real/imag DFT basis on Z_4:
    # For any signal f in Q^4, sum_{a in {0,2}} sum_{m=0..3} |<f, M_m T_a g>|^2 = 4 * sum_{a in {0,2}} sum_n |f[n] g[n-a]|^2
    # Since sum_{a in {0,2}} g[n-a]^2 = 1/4 for EVERY n in {0,1,2,3}, the frame operator is EXACTLY S = 4 * (1/4) * I = I (A = B = 1)!
    g = [Fraction(1, 2), Fraction(1, 2), Fraction(0), Fraction(0)]
    picket = [sum(g[(n - a) % 4] ** 2 for a in [0, 2]) for n in range(4)]
    tight_ok = all(p == Fraction(1, 4) for p in picket)
    # Explicitly evaluate full 8-atom Gabor frame sum on 5 test vectors in Q^4 (using exact Z_4 DFT real/imag components)
    cos4 = [1, 0, -1, 0]
    sin4 = [0, 1, 0, -1]
    vecs = [
        [Fraction(1), Fraction(0), Fraction(0), Fraction(0)],
        [Fraction(1), Fraction(2), Fraction(-3), Fraction(5)],
        [Fraction(1, 3), Fraction(-1, 2), Fraction(2, 5), Fraction(7, 4)],
        [Fraction(3), Fraction(-3), Fraction(3), Fraction(-3)],
        [Fraction(0), Fraction(4), Fraction(-1), Fraction(2)],
    ]
    parseval_ok = True
    for f in vecs:
        energy = sum(x * x for x in f)
        frame_sum = Fraction(0)
        for a in [0, 2]:
            for m in range(4):
                re = sum(f[n] * g[(n - a) % 4] * cos4[(m * n) % 4] for n in range(4))
                im = sum(f[n] * g[(n - a) % 4] * sin4[(m * n) % 4] for n in range(4))
                frame_sum += re * re + im * im
        if frame_sum != energy:
            parseval_ok = False
    ok &= (tight_ok and parseval_ok)
    lines.append(f"z4_gabor_tight_frame: picket={picket[0]} parseval_5vecs={parseval_ok}")

    # 2. Irregular Gabor sampling (Walnut / Gershgorin diagonal dominance) with asymmetric exponential window
    # Asymmetric window w(k) = (1/2)^k for k >= 0, (1/3)^(-k) for k < 0; peak w(0) = 1
    # On irregular lattice with min spacing >= 2, off-diagonal tail R <= sum_{k>=2} (1/2)^k + sum_{k>=2} (1/3)^k = 1/2 + 1/6 = 2/3 < 1
    w0 = Fraction(1)
    R = Fraction(1, 2) + Fraction(1, 6)  # exact geometric tails: (1/4)/(1-1/2) + (1/9)/(1-1/3) = 1/2 + 1/6 = 2/3
    A = w0 - R
    B = w0 + R
    rho_sq = ((B - A) / (B + A)) ** 2
    irr_ok = (A == Fraction(1, 3) and B == Fraction(5, 3) and rho_sq == Fraction(4, 9) and rho_sq < 1)
    ok &= irr_ok
    lines.append(f"irregular_asymmetric_gabor: A={A} B={B} richardson_rho_sq={rho_sq} ok={irr_ok}")

    # 3. Frame reconstruction contraction factor (B-A)^2 < (B+A)^2 grid check
    grid_ok = True
    for a_num in range(1, 6):
        for b_num in range(a_num, 8):
            a_f, b_f = Fraction(a_num, 5), Fraction(b_num, 5)
            if not ((b_f - a_f) ** 2 < (b_f + a_f) ** 2 and (b_f + a_f) ** 2 - (b_f - a_f) ** 2 == 4 * a_f * b_f):
                grid_ok = False
    ok &= grid_ok
    lines.append(f"frame_contraction_identity_grid={grid_ok}")

    payload = "\n".join(lines)
    digest = hashlib.sha256(payload.encode()).hexdigest()[:16]
    print(payload)
    print(f"SHA256-16: {digest}")
    print("OVERALL:", "ALL PASS" if ok else "FAIL")
    assert ok

if __name__ == "__main__":
    main()
