"""Exact-Q verifier for arXiv:2612.02943 (Trajectory-Drift Dynamic Inference spatially adaptive restoration savings)."""
import hashlib

def main():
    n_e, n_h, s_e, s_h = 40, 24, 4, 16
    dyn_cost = n_e * s_e + n_h * s_h
    unif_cost = (n_e + n_h) * s_h
    assert dyn_cost == 544 < 1024 == unif_cost
    line = f"dyn_cost={dyn_cost} unif_cost={unif_cost} saved={unif_cost - dyn_cost}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
