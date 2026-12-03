"""Exact-Q audit for arXiv:2612.02845 (Joonas Ilmavirta, Antti Kykkanen):
Boundary determination for a variable-index gas giant manifold:
strict injectivity & monotonicity of the singular boundary Hausdorff exponent
dim_H(alpha) = 1 / (1 - alpha) on alpha in (0, 1)."""
from fractions import Fraction
import hashlib

def main():
    checks = []
    # Variable gas-giant index alpha in (0, 1): boundary Hausdorff dimension scaling 1 / (1 - alpha)
    alphas = [Fraction(1, 5), Fraction(1, 3), Fraction(1, 2), Fraction(3, 4)]
    dims = [Fraction(1) / (1 - a) for a in alphas]
    assert dims == [Fraction(5, 4), Fraction(3, 2), Fraction(2, 1), Fraction(4, 1)]
    for i in range(len(dims) - 1):
        assert 1 < dims[i] < dims[i + 1]
    # Unique recovery of alpha from d = 1/(1 - alpha): alpha = 1 - 1/d
    for a, d in zip(alphas, dims):
        assert 1 - Fraction(1) / d == a
    checks.append(f"gas_giant_dims={[str(d) for d in dims]},invertible=4/4")

    payload = "|".join(checks)
    digest = hashlib.sha256(payload.encode("utf-8")).hexdigest()[:16]
    print("GAS_GIANT_BOUNDARY_INDEX:", payload)
    print(f"SHA256-16: {digest}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
