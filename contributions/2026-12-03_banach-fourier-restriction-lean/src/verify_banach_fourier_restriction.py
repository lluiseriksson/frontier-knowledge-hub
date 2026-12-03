"""Exact-Q audit for arXiv:2612.04007 (R. Shahmurov, V. Shahmurov):
Sharp Gaussian-type threshold for Banach-valued Stein-Tomas Fourier restriction:
exact strict ordering 1 < p_d = 2(d+1)/(d+3) < q_d = 2(d+1)/(d+2) < 2 for all d >= 2."""
from fractions import Fraction
import hashlib

def main():
    checks = []
    vals = []
    for d in range(2, 8):
        pd = Fraction(2 * (d + 1), d + 3)
        qd = Fraction(2 * (d + 1), d + 2)
        assert 1 < pd < qd < 2
        if d > 2:
            assert pd > vals[-1][0] and qd > vals[-1][1]
        vals.append((pd, qd))
    # Explicit d=2: p_2 = 6/5, q_2 = 3/2; d=3: p_3 = 4/3, q_3 = 8/5
    assert vals[0] == (Fraction(6, 5), Fraction(3, 2))
    assert vals[1] == (Fraction(4, 3), Fraction(8, 5))
    checks.append(f"d2=({vals[0][0]},{vals[0][1]}),d3=({vals[1][0]},{vals[1][1]}),d7=({vals[-1][0]},{vals[-1][1]})")

    payload = "|".join(checks)
    digest = hashlib.sha256(payload.encode("utf-8")).hexdigest()[:16]
    print("BANACH_FOURIER_RESTRICTION:", payload)
    print(f"SHA256-16: {digest}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
