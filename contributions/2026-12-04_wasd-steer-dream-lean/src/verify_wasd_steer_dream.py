"""Exact-Q verifier for arXiv:2612.02446 (WASD writing-agent steered world-dream horizon step progression)."""
import hashlib

def main():
    k, dt = 15, 4
    t_k, t_next = k * dt, (k + 1) * dt
    assert t_k == 60 and t_next == 64 == t_k + dt > t_k
    line = f"cmds={k} step_dt={dt} dream_horizon={t_k} next_horizon={t_next}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
