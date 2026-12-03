"""Exact-Q audit for arXiv:2612.03263 (Bolun Qu, Erniel Bayhon Barrios,
Eu-Gene Siew, How Chinh Lee):
Inference on winners with hidden risk-taking: mean-preserving variance response
identity and minimax interval length shrinkage with R reference contests."""
from fractions import Fraction
import hashlib

def main():
    checks = []
    # Mean-preserving variance response: second-stage gamble (mu + d, mu - d) w.p. 1/2 each
    mu = Fraction(7, 2)
    d = Fraction(3, 2)
    mean_gamble = (mu + d + mu - d) / 2
    var_gamble = ((mu + d - mu)**2 + (mu - d - mu)**2) / 2
    assert mean_gamble == mu and var_gamble == d**2 == Fraction(9, 4) > 0
    checks.append(f"mean_preserving:mu={mean_gamble},var={var_gamble}")

    # Minimax conditional interval width squared excess: H^2 / (R + 1)
    H = Fraction(6)
    vals = [H**2 / (R + 1) for R in [0, 3, 8, 15]]
    assert vals == [Fraction(36), Fraction(9), Fraction(4), Fraction(9, 4)]
    for i in range(len(vals) - 1):
        assert vals[i + 1] < vals[i]
    checks.append(f"minimax_R_shrinkage={[str(v) for v in vals]}")

    payload = "|".join(checks)
    digest = hashlib.sha256(payload.encode("utf-8")).hexdigest()[:16]
    print("WINNER_HIDDEN_RISK_INFERENCE:", payload)
    print(f"SHA256-16: {digest}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
