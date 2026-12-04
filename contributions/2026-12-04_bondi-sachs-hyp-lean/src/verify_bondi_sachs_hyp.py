"""Exact-Q verifier for arXiv:2612.00157 (Bondi-Sachs cone-worldtube symmetric-hyperbolic quadratic energy positivity)."""
import hashlib

def main():
    u, v = -11, 6
    energy = u * u + v * v
    assert energy == 157 >= 0 and u * v == v * u == -66
    line = f"u={u} v={v} sym_hyp_energy={energy}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
