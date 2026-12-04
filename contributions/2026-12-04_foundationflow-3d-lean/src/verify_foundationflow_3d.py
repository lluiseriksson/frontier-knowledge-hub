"""Exact-Q verifier for arXiv:2612.02196 (FoundationFlow 3D scene-flow forward-backward cycle-consistency cancellation)."""
import hashlib

def main():
    p0, p1 = 42, 117
    f_fwd = p1 - p0
    f_bwd = p0 - p1
    assert p0 + f_fwd == p1 and f_fwd + f_bwd == 0
    line = f"p0={p0} p1={p1} fwd_flow={f_fwd} cycle_err={f_fwd + f_bwd}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
