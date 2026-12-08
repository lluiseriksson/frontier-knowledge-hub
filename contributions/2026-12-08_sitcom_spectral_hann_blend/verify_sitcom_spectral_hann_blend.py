"""Exact zero-float verifier for arXiv:2612.11378 (SitCom Spectral Hann-Blend Eq. 1)."""

from fractions import Fraction
import hashlib
import json


def clip01(u: Fraction) -> Fraction:
    if u <= 0:
        return Fraction(0)
    if u >= 1:
        return Fraction(1)
    return u


def clip_coord(f: Fraction, f_low: Fraction, f_high: Fraction) -> Fraction:
    assert f_low < f_high
    return clip01((f - f_low) / (f_high - f_low))


def blend_freq(w: Fraction, g: Fraction, h_o: Fraction, h_d: Fraction) -> Fraction:
    return w * g * h_o + (Fraction(1) - w) * h_d


def main() -> int:
    checks = 0
    transcript: list[str] = []

    # 1. Exact Pythagorean rational points (cos^2, sin^2) = (w, 1-w) Partition of Unity
    triples = ((1, 0, 1), (4, 3, 5), (12, 5, 13), (15, 8, 17), (1, 1, None), (0, 1, 1))
    weights: list[Fraction] = []
    for c, s, h in triples:
        if h is None:
            # Midpoint angle pi/4: cos^2 = 1/2, sin^2 = 1/2
            w = Fraction(1, 2)
        else:
            w = Fraction(c * c, h * h)
            w_comp = Fraction(s * s, h * h)
            assert w + w_comp == Fraction(1)
        weights.append(w)
        assert Fraction(0) <= w <= Fraction(1)
        checks += 1

    # 2. Convexity and pure omni/HATS limits for blended transfer function eq:blend
    for g in (Fraction(4, 5), Fraction(1), Fraction(6, 5)):
        for h_o in (Fraction(-3, 2), Fraction(2), Fraction(7, 3)):
            for h_d in (Fraction(-1, 2), Fraction(1), Fraction(5, 2)):
                a = g * h_o
                lo, hi = (a, h_d) if a <= h_d else (h_d, a)
                for w in weights:
                    h_hat = blend_freq(w, g, h_o, h_d)
                    assert lo <= h_hat <= hi
                    # Cross-fade defect identity h_hat - h_d = w * (g * h_o - h_d)
                    assert h_hat - h_d == w * (a - h_d)
                    checks += 1
                assert blend_freq(Fraction(1), g, h_o, h_d) == a
                assert blend_freq(Fraction(0), g, h_o, h_d) == h_d
                assert blend_freq(Fraction(1, 2), g, h_o, h_d) == (a + h_d) / 2
                checks += 3
    transcript.append("blend_convexity:ok")

    # 3. Monotone frequency coordinate clipping on crossover band [f_low, f_high]
    f_low, f_high = Fraction(250), Fraction(1000)
    freqs = (
        Fraction(0), Fraction(250), Fraction(400), Fraction(625),
        Fraction(850), Fraction(1000), Fraction(2400),
    )
    vals = [clip_coord(f, f_low, f_high) for f in freqs]
    assert vals[0] == 0 and vals[1] == 0
    assert vals[3] == Fraction(1, 2)
    assert vals[5] == 1 and vals[6] == 1
    for i in range(len(vals) - 1):
        assert Fraction(0) <= vals[i] <= vals[i + 1] <= Fraction(1)
        checks += 1
    transcript.append("clip_monotone:ok")

    # 4. Midpoint energy sum identity for equal RMS channels
    for e_rms in (Fraction(1, 2), Fraction(9, 4)):
        h_hat = blend_freq(Fraction(1, 2), Fraction(1), e_rms, e_rms)
        assert h_hat == e_rms
        checks += 1

    payload = json.dumps({"checks": checks, "transcript": transcript}, sort_keys=True)
    cert_sha = hashlib.sha256(payload.encode("utf-8")).hexdigest()
    print(f"CHECKS={checks}")
    print(f"CERT_SHA256={cert_sha}")
    print("OVERALL: ALL PASS")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
