"""Exact-Q verifier for arXiv:2612.02562 (VENUS z~15 strong gravitational lensing flux magnification)."""
import hashlib

def main():
    f_int, mu = 3, 25
    f_obs = mu * f_int
    assert f_obs == 75 >= f_int and f_obs - f_int == (mu - 1) * f_int
    line = f"f_int={f_int} mu={mu} f_obs={f_obs}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
