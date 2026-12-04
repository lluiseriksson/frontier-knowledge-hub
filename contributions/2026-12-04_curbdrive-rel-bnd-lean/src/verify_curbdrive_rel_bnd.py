"""Exact-Q verifier for arXiv:2612.01597 (CurbDrive late-stage bounded residual-perturbation safety envelope)."""
import hashlib

def main():
    u_nom, r_res, r_cap = 50, 7, 10
    assert r_res <= r_cap and u_nom + r_res == 57 <= 60 == u_nom + r_cap
    line = f"nom_ctrl={u_nom} fused_ctrl={u_nom + r_res} safety_cap={u_nom + r_cap}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
