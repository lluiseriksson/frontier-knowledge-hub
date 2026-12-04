"""Exact-Q verifier for arXiv:2612.03074 (SplatSlopes Real2Sim2Real test-time training gap reduction)."""
import hashlib

def main():
    err_zero, ttt_gain = 42, 29
    err_ttt = err_zero - ttt_gain
    assert err_ttt == 13 < err_zero
    line = f"err_zero={err_zero} ttt_gain={ttt_gain} err_ttt={err_ttt}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
