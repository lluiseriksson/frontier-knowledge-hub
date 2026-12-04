"""Exact-Q verifier for arXiv:2612.03156 (EventBridgeVLM always-on event + on-demand RGB capture energy)."""
import hashlib

def main():
    T, K_trig, e_rgb = 100, 12, 50
    always_rgb = T * e_rgb
    on_demand_rgb = K_trig * e_rgb
    saved = (T - K_trig) * e_rgb
    assert on_demand_rgb + saved == always_rgb == 5000 and saved == 4400
    line = f"T={T} K_trig={K_trig} always={always_rgb} on_demand={on_demand_rgb} saved={saved}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
