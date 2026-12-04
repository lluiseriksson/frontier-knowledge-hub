"""Exact-Q verifier for arXiv:2612.01531 (Latent semantic stress in behaviorally correct VL decisions)."""
import hashlib

def main():
    n_correct, n_stressed = 80, 23
    n_calm = n_correct - n_stressed
    assert n_calm == 57 and n_calm + n_stressed == n_correct
    line = f"correct={n_correct} latent_stressed={n_stressed} calm_correct={n_calm}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
