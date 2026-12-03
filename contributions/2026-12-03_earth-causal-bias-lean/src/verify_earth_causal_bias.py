"""Exact-Q audit for arXiv:2612.03601 (Elizabeth A. Barnes, Lucas Howard, Karen A. McKinnon):
Causal collapse in autoregressive AI emulators of the coupled Earth system:
exact integer verification of uncoupled-component forecast error:
if true coupled dynamics is x_next = a*x + b*y while an uncoupled emulator predicts a*x,
the squared one-step forecast bias (x_next - a*x)^2 == (b*y)^2 > 0 whenever b != 0 and y != 0!"""
import hashlib

def main():
    checks = []
    for a, x, b, y in ((2, 10, 3, 4), (1, -5, -2, 6), (3, 7, 0, 5)):
        err2 = ((a * x + b * y) - a * x) ** 2
        assert err2 == (b * y) ** 2 >= 0
        assert (err2 > 0) == (b != 0 and y != 0)
    checks.append("earth_causal_bias:uncoupled_error_iff=3/3")
    payload = "|".join(checks)
    print("EARTH_CAUSAL_BIAS:", payload)
    print(f"SHA256-16: {hashlib.sha256(payload.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
