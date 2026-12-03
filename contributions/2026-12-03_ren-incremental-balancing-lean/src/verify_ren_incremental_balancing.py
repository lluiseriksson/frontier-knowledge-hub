"""Exact-Q audit for arXiv:2612.03479 (Yu Kawano, Fahim Shakib):
Generalized incremental balancing for recurrent equilibrium networks (RENs):
exact incremental quadratic constraint (IQC) for [0, 1]-slope-restricted ReLU
(relu(x) - relu(y))^2 <= (x - y) * (relu(x) - relu(y))."""
from fractions import Fraction
import hashlib

def relu(x): return x if x > 0 else Fraction(0)

def main():
    checks = []
    pts = [Fraction(-5, 2), Fraction(-1), Fraction(0), Fraction(3, 4), Fraction(7, 3)]
    cnt = 0
    for x in pts:
        for y in pts:
            dx = x - y
            dr = relu(x) - relu(y)
            # Slope-restricted [0, 1] incremental quadratic constraint (IQC):
            # 0 <= dr * (dx - dr)  <=>  dr^2 <= dx * dr
            assert 0 <= dr * (dx - dr)
            assert dr * dr <= dx * dr
            cnt += 1
    checks.append(f"ren_relu_iqc_pairs={cnt}/{cnt}")

    payload = "|".join(checks)
    digest = hashlib.sha256(payload.encode("utf-8")).hexdigest()[:16]
    print("REN_INCREMENTAL_BALANCING:", payload)
    print(f"SHA256-16: {digest}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
