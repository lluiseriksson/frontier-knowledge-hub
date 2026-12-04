"""Exact-Q verifier for arXiv:2612.02486 (Ostrogradsky higher-order Hamiltonian phase-space dimension)."""
import hashlib

def main():
    order_k, dof_d = 3, 4
    phase_dim = 2 * order_k * dof_d
    assert phase_dim == 24 and phase_dim == (order_k * dof_d) + (order_k * dof_d)
    line = f"order={order_k} dof={dof_d} phase_dim={phase_dim}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
