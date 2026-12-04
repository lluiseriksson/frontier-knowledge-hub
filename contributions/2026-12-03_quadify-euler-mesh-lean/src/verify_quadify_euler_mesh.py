#!/usr/bin/env python3
"""Exact-Q verifier for arXiv:2612.00535 (QUADify quad-dominant mesh topology)."""
import hashlib
from fractions import Fraction

def main() -> None:
    # Closed pure-quad meshes: cube (g=0, V=8, E=12, F=6), subdivided torus (g=1, V=16, E=32, F=16)
    meshes = [("cube", 8, 12, 6, 0), ("torus4x4", 16, 32, 16, 1)]
    lines = []
    for name, v, e_q, f_q, g in meshes:
        assert e_q == 2 * f_q
        assert v - e_q + f_q == 2 - 2 * g
        e_t, f_t = e_q + f_q, 2 * f_q
        assert e_t == 3 * f_q
        assert v - e_t + f_t == 2 - 2 * g
        lines.append(f"{name}: F_q/F_t={Fraction(f_q, f_t)} E_q/E_t={Fraction(e_q, e_t)} chi={v-e_q+f_q}")
    digest = hashlib.sha256("\n".join(lines).encode()).hexdigest()[:16]
    print("\n".join(lines))
    print(f"SHA256-16: {digest}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
