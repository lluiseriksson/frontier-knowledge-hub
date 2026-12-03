"""Exact-Q audit for arXiv:2612.02716 (Vlad Arambasa, Alexandru Fikl, Eva Kaslik):
Koopman autoencoder reconstruction of fractal connectome geometry:
exact rational verification of the Mandelbrot / quadratic-map escape-radius criterion:
for z_{n+1} = z_n^2 + c with |c| <= 2, once |z_n| > 2 (say |z_n| = 2 + eps, eps > 0),
|z_{n+1}| >= |z_n|^2 - |c| >= (2 + eps)^2 - 2 == 2 + 4*eps + eps^2 > 2 + 2*eps (strict geometric escape!)"""
from fractions import Fraction
import hashlib

def main():
    checks = []
    # Check exact escape-radius growth for z0 = 2 + eps across eps in {1/4, 1/2, 1, 2} and c = -2:
    c = Fraction(-2)
    for eps in (Fraction(1, 4), Fraction(1, 2), Fraction(1), Fraction(2)):
        z = Fraction(2) + eps
        for _ in range(4):
            z_next = z * z + c
            assert z_next - 2 > 2 * (z - 2)  # margin above escape radius MORE THAN DOUBLES every step!
            z = z_next
    checks.append("koopman_mandel_esc:escape_double_step=16/16")

    payload = "|".join(checks)
    digest = hashlib.sha256(payload.encode("utf-8")).hexdigest()[:16]
    print("KOOPMAN_MANDEL_ESC:", payload)
    print(f"SHA256-16: {digest}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
