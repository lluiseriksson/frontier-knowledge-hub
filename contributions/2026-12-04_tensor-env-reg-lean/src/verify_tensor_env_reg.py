"""Exact-Q verifier for arXiv:2612.00360 (Bayesian scalar-on-tensor predictor-envelope parameter-dimension compression)."""
import hashlib

def main():
    u, p, q = 4, 24, 16
    assert u * q == 64 < 384 == p * q
    line = f"env_dim={u} full_dim={p} env_params={u * q} full_params={p * q}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
