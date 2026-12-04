"""Exact-Q verifier for arXiv:2612.01202 (Social video dense gaze dynamics pairwise dyad count)."""
import hashlib

def main():
    n_people = 5
    dyads = n_people * (n_people - 1) // 2
    assert 2 * dyads == n_people * (n_people - 1) == 20 and dyads == 10
    line = f"people={n_people} undirected_gaze_dyads={dyads}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
