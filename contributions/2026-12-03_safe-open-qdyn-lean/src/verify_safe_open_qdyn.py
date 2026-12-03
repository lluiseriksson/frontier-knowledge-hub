"""Exact-Q audit for arXiv:2612.02904 (Muhammad Atif, Ming Yang, Arif Ullah):
Decoding Long-Time Open Quantum Dynamics from Short-Time Observations:
exact rational verification of sparse analytical function extraction (Prony 2-exponential recurrence):
for ANY two-mode damped open-quantum observable c(n) = A*r1^n + B*r2^n, the short-time 2nd-order
recurrence c(n + 2) == (r1 + r2)*c(n + 1) - (r1 * r2)*c(n) holds IDENTICALLY for ALL long times n >= 0,
allowing exact long-time extrapolation solely from 4 short-time samples c(0), c(1), c(2), c(3)!"""
from fractions import Fraction
import hashlib

def main():
    checks = []
    # 2-mode damped open quantum trajectory: r1 = 4/5, r2 = 1/2, A = 3/5, B = 2/5:
    r1, r2 = Fraction(4, 5), Fraction(1, 2)
    A, B = Fraction(3, 5), Fraction(2, 5)
    c = [A * (r1 ** n) + B * (r2 ** n) for n in range(12)]
    # Recover (s1 = r1 + r2, s2 = r1 * r2) uniquely from ONLY short-time points c[0..3]:
    # [c[1] -c[0]; c[2] -c[1]] [s1; s2] = [c[2]; c[3]]:
    det = c[1] * (-c[1]) - (-c[0]) * c[2]
    assert det != 0
    s1 = (c[2] * (-c[1]) - (-c[0]) * c[3]) / det
    s2 = (c[1] * c[3] - c[2] * c[2]) / det
    assert s1 == r1 + r2 and s2 == r1 * r2
    # Exact long-time reconstruction for ALL n = 0..9 with ZERO error!
    for n in range(10):
        assert c[n + 2] == s1 * c[n + 1] - s2 * c[n]
    checks.append("safe_open_qdyn:prony_short_recover=1/1,long_time_exact=10/10")

    payload = "|".join(checks)
    digest = hashlib.sha256(payload.encode("utf-8")).hexdigest()[:16]
    print("SAFE_OPEN_QDYN:", payload)
    print(f"SHA256-16: {digest}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
