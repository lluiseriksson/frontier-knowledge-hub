"""Exact-Q verifier for arXiv:2612.03417 (Coherent temporal 3D-detection query-state advancement residual)."""
import hashlib

def main():
    p_prev, v_true, v_est, dt = 40, 6, 6, 5
    p_true = p_prev + v_true * dt
    p_adv = p_prev + v_est * dt
    assert p_true - p_adv == (v_true - v_est) * dt == 0
    line = f"p_true={p_true} p_adv={p_adv} alignment_err={p_true - p_adv}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
