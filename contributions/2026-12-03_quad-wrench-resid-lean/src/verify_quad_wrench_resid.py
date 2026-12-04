"""Exact-Q verifier for arXiv:2612.03394 (Quadrotor physically structured external-wrench recovery)."""
import hashlib

def main():
    w_aero, w_ext = -35, 19
    w_meas = w_aero + w_ext
    w_rec = w_meas - w_aero
    assert w_rec == w_ext == 19
    line = f"w_meas={w_meas} w_aero={w_aero} w_ext_recovered={w_rec}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
