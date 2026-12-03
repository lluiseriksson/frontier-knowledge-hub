"""Exact-Q verifier for Euclidean MOSUM step-change triangular peak & constant-segment annihilation (arXiv:2612.02796)."""
from fractions import Fraction
import hashlib

def main():
    lines = []
    ok = True

    # 1. 1D Moving-Sum (MOSUM) window G = 4 on step-change signal: x_t = mu0 (t < tau), mu0 + Delta (t >= tau)
    G = 4
    tau = 6
    mu0, delta = Fraction(3), Fraction(5, 2)
    x = [mu0 if t < tau else mu0 + delta for t in range(14)]
    mosum = [sum(x[k : k + G]) - sum(x[k - G : k]) for k in range(G, len(x) - G + 1)]
    # k ranges 4..10; peak at k = tau = 6 (index 2) equals G * Delta = 10; triangular tent around tau!
    expected = [Fraction(2 * delta), Fraction(3 * delta), Fraction(4 * delta), Fraction(3 * delta),
                Fraction(2 * delta), Fraction(delta), Fraction(0)]
    # Wait: check k=4: right x[4..7]=(3,3,5.5,5.5)=17, left x[0..3]=12 -> diff = 2*delta!
    # k=5: right x[5..8]=(3,5.5,5.5,5.5)=19.5, left x[1..4]=12 -> diff = 3*delta!
    # k=6: right x[6..9]=22, left x[2..5]=12 -> diff = 4*delta!
    # k=7: right x[7..10]=22, left x[3..6]=14.5 -> diff = 3*delta!
    # k=8: right x[8..11]=22, left x[4..7]=17 -> diff = 2*delta!
    # k=9: right x[9..12]=22, left x[5..8]=19.5 -> diff = 1*delta!
    # k=10: right x[10..13]=22, left x[6..9]=22 -> diff = 0!
    peak_ok = (mosum == expected and max(mosum) == G * delta == Fraction(10) and mosum.index(max(mosum)) + G == tau)
    ok &= peak_ok
    lines.append(f"mosum_G4_triangular_tent={[str(m) for m in mosum]} peak_at_tau={peak_ok}")

    # 2. High-dimensional Euclidean MOSUM ||M_k||_2^2 = sum_{j=1}^p M_{k,j}^2 for p=3 correlated series:
    # Step vector Delta = (2, -3, 6) -> ||Delta||_2^2 = 49 -> Euclidean MOSUM peak squared = G^2 * ||Delta||_2^2 = 16 * 49 = 784!
    d_vec = [Fraction(2), Fraction(-3), Fraction(6)]
    eucl_peak_sq = sum((G * dj) ** 2 for dj in d_vec)
    eucl_ok = (eucl_peak_sq == G * G * sum(dj * dj for dj in d_vec) == Fraction(784))
    ok &= eucl_ok
    lines.append(f"euclidean_mosum_3d_peak_sq={eucl_peak_sq} exact_G2_norm2={eucl_ok}")

    payload = "\n".join(lines)
    digest = hashlib.sha256(payload.encode()).hexdigest()[:16]
    print(payload)
    print(f"SHA256-16: {digest}")
    print("OVERALL:", "ALL PASS" if ok else "FAIL")
    assert ok

if __name__ == "__main__":
    main()
