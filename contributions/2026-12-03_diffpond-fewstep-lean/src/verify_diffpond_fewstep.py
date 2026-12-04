"""Exact-Q verifier for arXiv:2612.03900 (DiffusionPOND few-step online RL rollout step savings)."""
import hashlib

def main():
    rollouts, t_full, t_few = 64, 50, 4
    saved = rollouts * (t_full - t_few)
    assert rollouts * t_full - rollouts * t_few == saved == 2944
    line = f"rollouts={rollouts} full={t_full} few={t_few} saved_nfe={saved}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
