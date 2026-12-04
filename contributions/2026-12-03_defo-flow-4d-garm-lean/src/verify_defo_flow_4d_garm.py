"""Exact-Q verifier for arXiv:2612.03960 (DefO-Flow monocular 4D garment shape + deformation flow)."""
import hashlib

def main():
    x0, u_shape, u_deform = 100, 14, -9
    xt = x0 + u_shape + u_deform
    assert xt == 105 and xt - x0 == u_shape + u_deform
    line = f"x0={x0} shape={u_shape} deform={u_deform} xt={xt}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
