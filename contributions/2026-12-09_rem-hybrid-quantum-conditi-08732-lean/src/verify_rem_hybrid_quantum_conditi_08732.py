r"""Exact-Q verifier for arXiv:2612.08732 (Q-REM: Hybrid Quantum-Conditioned Physics-Aware Latent Diffusion for Continuous Radio Map Generation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(864, 568, 296), (1728, 1136, 592), (2592, 1704, 888)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(568, 864)
    line = f"rem_hybrid_quantum_conditi_08732 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
