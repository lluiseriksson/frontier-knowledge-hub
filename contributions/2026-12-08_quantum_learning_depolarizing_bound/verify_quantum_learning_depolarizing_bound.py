"""Exact zero-float verifier for arXiv:2612.11662 (Noise-Robust Quantum Learning Advantage)."""

from fractions import Fraction
import hashlib
import json


def single_depol_2x2(p: Fraction, rho):
    tr = rho[0][0] + rho[1][1]
    q = Fraction(1) - p
    return (
        (q * rho[0][0] + p * tr / 2, q * rho[0][1]),
        (q * rho[1][0], q * rho[1][1] + p * tr / 2),
    )


def main() -> int:
    checks = 0
    transcript: list[str] = []

    # 1. Multiqubit depolarizing expansion weights sum to 1 (eq:main-replace)
    for n in (1, 2, 3, 4):
        for p in (Fraction(0), Fraction(1, 5), Fraction(1, 2), Fraction(4, 5)):
            q = Fraction(1) - p
            tot = Fraction(0)
            for s_mask in range(1 << n):
                k = s_mask.bit_count()
                tot += (q ** k) * (p ** (n - k))
            assert tot == Fraction(1)
            checks += 1

    # Single-qubit depolarizing purity contraction & trace preservation
    rho = ((Fraction(3, 4), Fraction(1, 4)), (Fraction(1, 4), Fraction(1, 4)))
    pur0 = rho[0][0] ** 2 + 2 * rho[0][1] ** 2 + rho[1][1] ** 2
    for p in (Fraction(1, 10), Fraction(1, 2), Fraction(1)):
        out = single_depol_2x2(p, rho)
        assert out[0][0] + out[1][1] == Fraction(1)
        pur_out = out[0][0] ** 2 + 2 * out[0][1] ** 2 + out[1][1] ** 2
        assert Fraction(1, 2) <= pur_out < pur0
        # Exact analytical purity formula: 1/2 + (1-p)^2 * (pur0 - 1/2)
        assert pur_out == Fraction(1, 2) + ((1 - p) ** 2) * (pur0 - Fraction(1, 2))
        checks += 1
    transcript.append("depolarizing_expansion_and_purity:ok")

    # 2. Exact stabilizer complexity potential nu(H) = sum_{0 != h in H} (2/3)^wt(h) (eq:main-nu)
    # 3-qubit repetition code stabilizer generators {(110), (011)} -> H = {000, 110, 011, 101}
    h_code = (0b110, 0b011, 0b101)
    nu_h = sum((Fraction(2, 3) ** h.bit_count() for h in h_code), Fraction(0))
    assert nu_h == 3 * Fraction(4, 9) == Fraction(4, 3)
    # Monotonic depth decay m * (1 - p^(W+1))^L_y decreasing in L_y
    m_cnt = Fraction(10)
    p_loc = Fraction(1, 2)
    w_len = 2
    base = Fraction(1) - (p_loc ** (w_len + 1))  # 7/8
    assert base == Fraction(7, 8)
    prev = m_cnt
    for ly in range(1, 6):
        bound = m_cnt * (base ** ly)
        assert Fraction(0) < bound < prev
        prev = bound
        checks += 1
    transcript.append("stabilizer_nu_depth_decay:ok")

    payload = json.dumps({"checks": checks, "transcript": transcript}, sort_keys=True)
    cert_sha = hashlib.sha256(payload.encode("utf-8")).hexdigest()
    print(f"CHECKS={checks}")
    print(f"CERT_SHA256={cert_sha}")
    print("OVERALL: ALL PASS")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
