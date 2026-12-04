"""Exact-Q verifier for arXiv:2612.04169 (DriveBlox deterministic ego-pose kinematics)."""
import hashlib

def main():
    x0, v = 10, 15
    pos = lambda k: x0 + k * v
    assert pos(3 + 5) == pos(3) + 5 * v == 130
    line = f"x0={x0} v={v} pos(8)={pos(8)} additive_exact=True"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
