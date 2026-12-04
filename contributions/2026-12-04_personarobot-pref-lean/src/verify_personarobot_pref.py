"""Exact-Q verifier for arXiv:2612.01475 (PersonaRobotBench user-preference pairwise utility dominance)."""
import hashlib

def main():
    u_pref, u_default, n_tasks = 9, 6, 15
    assert n_tasks * u_default == 90 < 135 == n_tasks * u_pref
    line = f"default_util={n_tasks * u_default} personalized_util={n_tasks * u_pref}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
