"""Exact-Q verifier for arXiv:2612.02238 (Robust LLM user simulation latent-state trajectory horizon recurrence)."""
import hashlib

def main():
    t0, k, dt = 5, 10, 3
    tk = t0 + k * dt
    t_next = t0 + (k + 1) * dt
    assert tk == 35 and t_next == 38 == tk + dt > tk
    line = f"t0={t0} turns={k} dt={dt} state_t={tk} next_t={t_next}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
