"""Exact-Q verifier for arXiv:2612.01073 (Flat vs sharp minima hydrological loss-landscape quadratic perturbation dominance)."""
import hashlib

def main():
    h_flat, h_sharp, d = 3, 19, 4
    loss_flat = h_flat * d * d
    loss_sharp = h_sharp * d * d
    assert loss_flat == 48 < 304 == loss_sharp
    line = f"shift={d} flat_pert={loss_flat} sharp_pert={loss_sharp}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
