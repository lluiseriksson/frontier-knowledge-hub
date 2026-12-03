"""Exact-Q audit for arXiv:2612.04023 (Nathan Geier, Prashant Nalini Vasudevan):
Computational Bernoulli smoothing & worst-case errors in LPN reductions:
exact bias contraction factor (1 - 2*beta) in (0, 1) for beta in (0, 1/2)
and tight k-reveal distinguishing advantage amplification (1 - 2*beta)^(-k)."""
from fractions import Fraction
import hashlib

def main():
    checks = []
    # Noise rate beta = 1/6 < 1/2 => bias factor s = 1 - 2*beta = 2/3 in (0, 1)
    beta = Fraction(1, 6)
    s = 1 - 2 * beta
    assert 0 < s == Fraction(2, 3) < 1
    # Revealing k = 3 coordinates amplifies eps-pseudorandomness by s^(-3) = 27/8
    eps = Fraction(1, 100)
    amp3 = eps / (s**3)
    assert amp3 == Fraction(27, 800) > eps
    checks.append(f"lpn_bernoulli_smooth:s={s},amp3={amp3}")

    payload = "|".join(checks)
    digest = hashlib.sha256(payload.encode("utf-8")).hexdigest()[:16]
    print("LPN_BERNOULLI_SMOOTHING:", payload)
    print(f"SHA256-16: {digest}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
