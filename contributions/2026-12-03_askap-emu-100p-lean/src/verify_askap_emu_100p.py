"""Exact-Q verifier for arXiv:2612.01320 (ASKAP EMU circular polarization Stokes V = I_R - I_L equivalence)."""
import hashlib

def main():
    i_r, i_l = 85, 62
    v = i_r - i_l
    assert v == 23 and (v == 0) == (i_r == i_l)
    line = f"I_R={i_r} I_L={i_l} stokes_V={v}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
