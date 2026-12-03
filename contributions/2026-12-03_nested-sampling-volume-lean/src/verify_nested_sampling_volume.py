"""Exact-Q audit for arXiv:2612.02244 (Vincent G. Fletcher, Livia B. Partay):
Sampling the melting point with nested sampling (finite-size effects):
exact geometric prior-volume contraction X_k = (K/(K+1))^k and exact telescoping
shell-weight partition sum_{k=1}^M (X_{k-1} - X_k) + X_M = 1."""
from fractions import Fraction
import hashlib

def main():
    checks = []
    # K = 4 live walkers -> compression factor r = K/(K+1) = 4/5
    K = 4
    r = Fraction(K, K + 1)
    X = [r**k for k in range(6)]
    weights = [X[k - 1] - X[k] for k in range(1, 6)]
    assert all(w > 0 for w in weights)
    # Exact prior-volume conservation: sum of collected shells + remaining live volume == 1!
    assert sum(weights) + X[5] == 1
    checks.append(f"nested_sampling:K={K},X5={X[5]},sum_w+X5=1")

    payload = "|".join(checks)
    digest = hashlib.sha256(payload.encode("utf-8")).hexdigest()[:16]
    print("NESTED_SAMPLING_VOLUME:", payload)
    print(f"SHA256-16: {digest}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
