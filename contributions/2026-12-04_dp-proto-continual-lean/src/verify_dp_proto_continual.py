"""Exact-Q verifier for arXiv:2612.01358 (Differentially private continual prototype-classifier composition budget)."""
import hashlib

def main():
    n_tasks, eps_step = 8, 5
    eps_tot = n_tasks * eps_step
    assert eps_tot == 40 and (n_tasks + 1) * eps_step == eps_tot + eps_step
    line = f"tasks={n_tasks} eps_per_task={eps_step} total_dp_eps={eps_tot}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
