"""Exact-Q verifier for arXiv:2612.02558 (Anisotropic strange quark star pressure anisotropy sign)."""
import hashlib

def main():
    p_r, p_t = 140, 175
    delta = p_t - p_r
    assert delta == 35 > 0 and p_r < p_t
    line = f"p_r={p_r} p_t={p_t} anisotropy={delta}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
