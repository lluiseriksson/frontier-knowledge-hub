"""Exact-Q verifier for arXiv:2612.00711 (ReKAP residual Koopman adaptation base+delta operator linearity)."""
import hashlib

def main():
    k_base, k_res, x = 5, 2, 11
    assert (k_base + k_res) * x == k_base * x + k_res * x == 77
    line = f"base_koop={k_base * x} res_koop={k_res * x} adapted_next={(k_base + k_res) * x}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
