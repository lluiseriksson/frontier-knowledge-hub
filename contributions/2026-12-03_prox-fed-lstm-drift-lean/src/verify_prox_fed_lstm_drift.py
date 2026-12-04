"""Exact-Q verifier for arXiv:2612.03245 (Proximal federated LSTM non-IID client drift penalty)."""
import hashlib

def main():
    loss_local, mu, w_local, w_global = 30, 2, 17, 11
    prox_obj = loss_local + mu * (w_local - w_global) ** 2
    assert prox_obj == 102 >= loss_local
    assert loss_local + mu * (w_global - w_global) ** 2 == loss_local
    line = f"loss={loss_local} prox_obj={prox_obj} drift_pen={prox_obj - loss_local}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
